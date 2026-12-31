
import gradio as gr
from service import submit_review, restaurant_statistics


def handle_submit(content):
    message = submit_review(content)
    statistics = restaurant_statistics()
    return message, statistics


with gr.Blocks(title="AI 校園餐廳評論分析") as demo:

    gr.Markdown("# AI 校園餐廳評論分析")
    gr.Markdown("請輸入校園餐廳的用餐心得，系統將透過 AI 自動分析評分與情緒。")

    with gr.Group():

        gr.Markdown("## 新增評論")

        review_input = gr.Textbox(
            label="評論內容",
            placeholder="例如：二餐的咖哩飯很好吃，份量也很多",
            lines=4
        )

        submit_button = gr.Button(
            "送出評論",
            variant="primary"
        )

        message_output = gr.Textbox(
            label="處理結果",
            interactive=False
        )

    with gr.Group():

        gr.Markdown("## 餐廳統計")

        statistics_output = gr.Dataframe(
            headers=[
                "餐廳",
                "評論數",
                "平均評分",
                "正面評論數"
            ],
            datatype=["str", "number", "str", "number"],
            value=restaurant_statistics(),
            interactive=False
        )

        refresh_button = gr.Button("重新整理統計")

    submit_button.click(
        fn=handle_submit,
        inputs=review_input,
        outputs=[message_output, statistics_output]
    )

    refresh_button.click(
        fn=restaurant_statistics,
        outputs=statistics_output
    )


if __name__ == "__main__":
    demo.launch(share=True)
