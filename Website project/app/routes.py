import json
from functools import wraps
from urllib.parse import urlparse

from flask import (
    Blueprint,
    current_app,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from .db import execute, query_all, query_one

bp = Blueprint("main", __name__)


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("is_admin"):
            return redirect(url_for("main.admin_login", next=request.path))
        return view(*args, **kwargs)

    return wrapped


def hydrate(item: dict) -> dict:
    enriched = dict(item)
    enriched["tags"] = json.loads(item.get("tags_json") or "[]")
    enriched["host"] = urlparse(item["source_url"]).netloc.replace("www.", "")
    return enriched


@bp.route("/")
def home():
    field_filter = request.args.get("field", "").strip()
    type_filter = request.args.get("type", "").strip()
    status_filter = request.args.get("status", "").strip()
    search = request.args.get("q", "").strip()

    clauses = []
    params: list[str] = []

    if field_filter:
        clauses.append("field = ?")
        params.append(field_filter)
    if type_filter:
        clauses.append("opportunity_type = ?")
        params.append(type_filter)
    if status_filter:
        clauses.append("status = ?")
        params.append(status_filter)
    if search:
        clauses.append("(title LIKE ? OR organization LIKE ? OR summary LIKE ? OR tags_json LIKE ?)")
        wildcard = f"%{search}%"
        params.extend([wildcard, wildcard, wildcard, wildcard])

    where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    records = query_all(
        f"""
        SELECT opportunities.*, sources.name AS source_name
        FROM opportunities
        LEFT JOIN sources ON sources.id = opportunities.source_id
        {where}
        ORDER BY featured DESC, COALESCE(application_end, '9999-12-31') ASC, title ASC
        """,
        tuple(params),
    )

    filters = {
        "fields": [row["field"] for row in query_all("SELECT DISTINCT field FROM opportunities ORDER BY field ASC")],
        "types": [row["opportunity_type"] for row in query_all("SELECT DISTINCT opportunity_type FROM opportunities ORDER BY opportunity_type ASC")],
        "statuses": [row["status"] for row in query_all("SELECT DISTINCT status FROM opportunities ORDER BY status ASC")],
    }

    featured = [hydrate(row) for row in query_all("SELECT * FROM opportunities WHERE featured = 1 ORDER BY updated_at DESC LIMIT 3")]
    stats = {
        "total": query_one("SELECT COUNT(*) AS count FROM opportunities")["count"],
        "government": query_one("SELECT COUNT(*) AS count FROM opportunities WHERE region = 'India' AND source_url LIKE '%gov%'")["count"],
        "with_pdf": query_one("SELECT COUNT(*) AS count FROM opportunities WHERE pdf_url IS NOT NULL AND pdf_url != ''")["count"],
        "open": query_one("SELECT COUNT(*) AS count FROM opportunities WHERE status = 'Open now'")["count"],
    }

    return render_template(
        "home.html",
        opportunities=[hydrate(row) for row in records],
        featured=featured,
        filters=filters,
        selected={"field": field_filter, "type": type_filter, "status": status_filter, "q": search},
        stats=stats,
    )


@bp.route("/opportunity/<slug>")
def opportunity_detail(slug: str):
    record = query_one(
        """
        SELECT opportunities.*, sources.name AS source_name, sources.notes AS source_notes
        FROM opportunities
        LEFT JOIN sources ON sources.id = opportunities.source_id
        WHERE opportunities.slug = ?
        """,
        (slug,),
    )
    if not record:
        return redirect(url_for("main.home"))
    return render_template("detail.html", item=hydrate(record))


@bp.route("/sources")
def sources():
    records = query_all(
        """
        SELECT sources.*, COUNT(opportunities.id) AS opportunity_count
        FROM sources
        LEFT JOIN opportunities ON opportunities.source_id = sources.id
        GROUP BY sources.id
        ORDER BY is_priority DESC, name ASC
        """
    )
    return render_template("sources.html", sources=records)


@bp.route("/health")
def health():
    return {"status": "ok", "service": "student-opportunity-hub"}


@bp.route("/api/opportunities")
def api_opportunities():
    records = query_all(
        """
        SELECT opportunities.*, sources.name AS source_name
        FROM opportunities
        LEFT JOIN sources ON sources.id = opportunities.source_id
        ORDER BY featured DESC, COALESCE(application_end, '9999-12-31') ASC, title ASC
        """
    )
    return jsonify([hydrate(row) for row in records])


@bp.route("/manifest.webmanifest")
def manifest():
    return jsonify(
        {
            "name": current_app.config["SITE_NAME"],
            "short_name": "OppHub",
            "description": "Student opportunities portal for internships, scholarships, fellowships, and research programs.",
            "start_url": "/",
            "scope": "/",
            "display": "standalone",
            "background_color": "#f4efe4",
            "theme_color": "#0f766e",
            "icons": [
                {
                    "src": url_for("static", filename="icons/icon.svg"),
                    "sizes": "any",
                    "type": "image/svg+xml",
                },
                {
                    "src": url_for("static", filename="icons/icon-maskable.svg"),
                    "sizes": "any",
                    "type": "image/svg+xml",
                    "purpose": "maskable",
                },
            ],
        }
    )


@bp.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        if request.form.get("password") == current_app.config["ADMIN_PASSWORD"]:
            session["is_admin"] = True
            flash("Admin access granted.", "success")
            return redirect(request.args.get("next") or url_for("main.admin_dashboard"))
        flash("Incorrect password.", "error")
    return render_template("admin_login.html")


@bp.route("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("main.home"))


@bp.route("/admin")
@admin_required
def admin_dashboard():
    records = query_all(
        """
        SELECT opportunities.*, sources.name AS source_name
        FROM opportunities
        LEFT JOIN sources ON sources.id = opportunities.source_id
        ORDER BY updated_at DESC
        """
    )
    sources_list = query_all("SELECT * FROM sources ORDER BY name ASC")
    return render_template("admin_dashboard.html", opportunities=[hydrate(row) for row in records], sources=sources_list)


@bp.route("/admin/opportunity/new", methods=["GET", "POST"])
@admin_required
def admin_create():
    return _save_opportunity()


@bp.route("/admin/opportunity/<int:item_id>/edit", methods=["GET", "POST"])
@admin_required
def admin_edit(item_id: int):
    item = query_one("SELECT * FROM opportunities WHERE id = ?", (item_id,))
    if not item:
        return redirect(url_for("main.admin_dashboard"))
    return _save_opportunity(item)


def _save_opportunity(existing: dict | None = None):
    sources_list = query_all("SELECT * FROM sources ORDER BY name ASC")
    if request.method == "POST":
        tags = [tag.strip() for tag in request.form.get("tags", "").split(",") if tag.strip()]
        values = (
            request.form["title"],
            request.form["slug"],
            request.form["opportunity_type"],
            request.form["organization"],
            request.form["field"],
            request.form["level"],
            request.form["region"],
            request.form["mode"],
            request.form["status"],
            request.form["summary"],
            request.form.get("eligibility"),
            request.form.get("benefits"),
            request.form.get("application_start"),
            request.form.get("application_end"),
            request.form.get("duration"),
            request.form.get("stipend"),
            request.form.get("location"),
            request.form.get("source_id") or None,
            request.form["source_url"],
            request.form.get("apply_url"),
            request.form.get("pdf_url"),
            request.form.get("pdf_title"),
            request.form.get("pdf_summary"),
            json.dumps(tags),
            1 if request.form.get("featured") else 0,
        )

        if existing:
            execute(
                """
                UPDATE opportunities
                SET title = ?, slug = ?, opportunity_type = ?, organization = ?, field = ?, level = ?,
                    region = ?, mode = ?, status = ?, summary = ?, eligibility = ?, benefits = ?,
                    application_start = ?, application_end = ?, duration = ?, stipend = ?, location = ?,
                    source_id = ?, source_url = ?, apply_url = ?, pdf_url = ?, pdf_title = ?,
                    pdf_summary = ?, tags_json = ?, featured = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
                """,
                values + (existing["id"],),
            )
            flash("Opportunity updated.", "success")
        else:
            execute(
                """
                INSERT INTO opportunities (
                    title, slug, opportunity_type, organization, field, level, region, mode, status,
                    summary, eligibility, benefits, application_start, application_end, duration,
                    stipend, location, source_id, source_url, apply_url, pdf_url, pdf_title,
                    pdf_summary, tags_json, featured
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                values,
            )
            flash("Opportunity created.", "success")
        return redirect(url_for("main.admin_dashboard"))

    record = hydrate(existing) if existing else None
    return render_template("admin_form.html", item=record, sources=sources_list)
