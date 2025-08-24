import gradio as gr
from course_coordinator_agent import CoordinatorAgent
from dotenv import load_dotenv
from openai.types.responses import ResponseTextDeltaEvent
from agents import Runner

load_dotenv(override=True)


async def run(query: str):
    coordinator_agent = CoordinatorAgent().get_agent()
    result = Runner.run_streamed(coordinator_agent, input=query)
    response = ""
    status = ""
    async for event in result.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent) and event.data.delta:
            response += event.data.delta
            yield response, status
        elif event.type == "run_item_stream_event":
            item = event.item
            item_type = getattr(item, "type", "")

            if item_type == "tool_call_item":
                tool_name = getattr(item.raw_item, 'name', '')
                log_msg = f"Tool call: {tool_name}\n"
                status += log_msg
                yield response, status


# Custom CSS for a modern, card-style layout and subtle gradient background
CSS = """
:root{--primary:#4F46E5;--muted:#6B7280}
body{background:linear-gradient(180deg,#0f1724 0%, #0b1220 100%);} 
.gradio-container{max-width:1200px;margin:28px auto;padding:0 20px}
#app-card{background:linear-gradient(180deg,rgba(255,255,255,0.98),#ffffff);border-radius:16px;padding:28px;box-shadow:0 20px 50px rgba(2,6,23,0.6)}
#title{font-family:Inter,ui-sans-serif,system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial;font-weight:800;color:var(--primary);text-align:left;font-size:28px}
#subtitle{color:var(--muted);margin-top:8px;margin-bottom:20px;line-height:1.5}
#query{min-height:72px}
#report{background:#ffffff;padding:22px;border-radius:12px;min-height:360px;max-height:64vh;overflow:auto;color:#0b1220;border:1px solid rgba(15,23,42,0.06)}

/* Force readable markdown text and ensure children inherit strong colors */
#report, #report *{color: #0b1220 !important; opacity:1 !important}
#report p, #report li{color:#0b1220 !important; font-size:15px; line-height:1.65; margin-bottom:10px}
#report h1, #report h2, #report h3{color:#071029 !important; font-weight:800; margin-top:8px}
#report ul, #report ol{padding-left:20px}
#report blockquote{border-left:3px solid rgba(11,17,34,0.06);padding-left:12px;color:#344054;background:transparent}
#report pre, #report code{background:#f3f4f6;padding:10px;border-radius:8px;display:block;overflow:auto;color:#0b1220}

/* Improve the visual divider and scrollbar for long outputs */
#report hr{border:none;border-top:1px solid rgba(15,23,42,0.06);margin:18px 0}
#report::-webkit-scrollbar{width:12px}
#report::-webkit-scrollbar-thumb{background:linear-gradient(180deg,#d1d5db,#9ca3af);border-radius:8px}

#logs{min-height:160px;font-family:Consolas,monospace,monospace;white-space:pre-wrap;background:#f8fafc;padding:12px;border-radius:8px}
.gr-button{border-radius:12px;padding:14px 20px;font-weight:700}
.primary-btn{background:linear-gradient(90deg,var(--primary),#7c3aed);color:#fff;border:none;box-shadow:0 8px 20px rgba(79,70,229,0.18)}
.secondary-btn{background:#4b5563;color:#fff;border:none}
.input-card{background:linear-gradient(180deg,rgba(15,23,42,0.05),rgba(15,23,42,0.02));padding:18px;border-radius:12px}
@media (max-width:900px){.gr-columns{flex-direction:column}}
"""


with gr.Blocks(css=CSS, theme=gr.themes.Soft(primary_hue="indigo")) as ui:
    with gr.Column(elem_id="app-card"):
        gr.Markdown("<h1 id='title'>Course Instructor Agent</h1>", elem_id="title")
        gr.Markdown("<div id='subtitle'>Turn a topic into a concise, high-quality course plan — curriculum, lessons, practice, and QA.</div>", elem_id="subtitle")
        with gr.Row():
            with gr.Column(scale=4, min_width=280):
                query_textbox = gr.Textbox(label="Course topic or prompt", placeholder="e.g. 'How to learn Python in 3 weeks'", elem_id="query")
                examples = [
                    "Create a beginner-friendly Python course for data analysis",
                    "Design a 4-week web development bootcamp with HTML, CSS, and JavaScript",
                    "How to learn machine learning fundamentals in 6 weeks",
                    "Create a course on mobile app development with Flutter",
                    "Design a practical SQL course for beginners"
                ]
                quick_examples = gr.Dropdown(label="Quick examples", choices=examples)
                with gr.Row():
                    run_button = gr.Button("Generate Course", variant="primary")
                    clear_button = gr.Button("Clear", variant="secondary")
            with gr.Column(scale=7, min_width=380):
                report = gr.Markdown(label="Report", elem_id="report")
                logs = gr.Textbox(label="Logs", placeholder="Logs will appear here", elem_id="logs")

        # Wire actions
        run_button.click(fn=run, inputs=query_textbox, outputs=[report, logs])
        query_textbox.submit(fn=run, inputs=query_textbox, outputs=[report, logs])
        quick_examples.change(lambda v: v, inputs=quick_examples, outputs=query_textbox)
        clear_button.click(lambda: ("", ""), outputs=[report, logs])

    ui.launch(inbrowser=True)