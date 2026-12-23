from workflows.trainer_workflow import trainer_app

def print_workflow_diagram():
    graph = trainer_app.get_graph()
    
    # Option A: Print Mermaid syntax (paste into https://mermaid.live)
    print("--- MERMAID SYNTAX ---")
    print(graph.draw_mermaid())
    
    # Option B: Print ASCII diagram directly in terminal (requires grandalf)
    # print("--- ASCII DIAGRAM ---")
    # print(graph.draw_ascii())



from pathlib import Path
from langchain_core.runnables.graph import MermaidDrawMethod


def save_workflow_diagram(output_dir: str = "docs"):
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    graph = trainer_app.get_graph()

    # 1. Always works offline: Save Mermaid Markdown (.mmd)
    mmd_path = Path(output_dir) / "trainer_workflow.mmd"
    mmd_path.write_text(graph.draw_mermaid(), encoding="utf-8")
    print(f"Saved Mermaid diagram to {mmd_path}")

    # 2. Save PNG via Mermaid API (requires internet + valid SSL)
    try:
        png_bytes = graph.draw_mermaid_png()
        png_path = Path(output_dir) / "trainer_workflow.png"
        png_path.write_bytes(png_bytes)
        print(f"Saved PNG image to {png_path}")
    except Exception as e:
        print(f"Mermaid.ink PNG export failed (likely corporate SSL/proxy): {e}")

    # 3. Offline PNG alternative (requires `pip install pyppeteer` or `playwright`)
    # png_bytes = graph.draw_mermaid_png(draw_method=MermaidDrawMethod.PYPPETEER)
