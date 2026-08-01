from landscape_report import render_markdown


def test_render_markdown_empty():
    md = render_markdown("juliomach", "sap-senior-devops-labs", [])
    assert "juliomach/sap-senior-devops-labs" in md
    assert "Runs fetched: **0**" in md


def test_render_markdown_row():
    runs = [
        {
            "status": "completed",
            "conclusion": "success",
            "name": "ci",
            "head_branch": "main",
            "event": "push",
            "html_url": "https://github.com/juliomach/sap-senior-devops-labs/actions/runs/1",
        }
    ]
    md = render_markdown("juliomach", "demo", runs)
    assert "| completed | success | ci | main | push |" in md
