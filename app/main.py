from fastapi import FastAPI
import pathlib

app = FastAPI(
    title="prism-observatory-145",
    description="Solve business, design and code problems with the methods of well-known books",
    version="0.1.0",
)

SKILLS_DIR = pathlib.Path(__file__).resolve().parent.parent / "skills"


def _discover_skills():
    """Discover skills from the skills directory."""
    skills = []
    if not SKILLS_DIR.is_dir():
        return skills
    for entry in sorted(SKILLS_DIR.iterdir()):
        if not entry.is_dir():
            continue
        skill_md = entry / "SKILL.md"
        if not skill_md.is_file():
            continue
        # Parse minimal frontmatter: read first lines for title
        title = entry.name
        author = ""
        category = "Uncategorized"
        try:
            text = skill_md.read_text(encoding="utf-8").strip()
            lines = text.split("\n")
            for line in lines:
                line = line.strip()
                if line.startswith("**Category**:"):
                    category = line.split(":", 1)[1].strip()
                elif line.startswith("**-***"):
                    # skip category header line
                    pass
                elif line.startswith("- **"):
                    # generic metadata line, skip
                    pass
                elif line.startswith("title"):
                    # skip, handled by dir name
                    pass
            # Try to extract title from first non-frontmatter line if available
            # For now, use directory name
        except Exception:
            pass
        skills.append(
            {
                "id": entry.name,
                "title": title,
                "category": category,
                "description": str(skill_md) if False else "",
            }
        )
    return skills


@app.get("/health", response_model=dict)
async def health():
    return {"status": "ok", "service": "prism-observatory-145"}


@app.get("/skills", response_model=dict)
async def list_skills():
    skills = _discover_skills()
    return {"skills": skills}
