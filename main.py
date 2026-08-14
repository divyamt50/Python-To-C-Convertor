import os
from openai import OpenAI
from dotenv import load_dotenv
import gradio as gr
import subprocess
import time

load_dotenv()

API_KEY = os.getenv("GROQ_API")
BASE_URL = "https://api.groq.com/openai/v1"
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)



def translate_python(python_code):

    start = time.perf_counter()

    exec(python_code)

    python_time = time.perf_counter() - start

    print(f"Python execution time: {python_time:.6f} seconds")

    system_prompt = {"role":"system", "content":"Convert Python code into high-performance C++ code. Return only the C++ code."}


    try:
        cpp_response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                    system_prompt,
                    {"role":"user", "content":python_code}
                ]
            )
    except Exception as e:
        print(e)

    cpp_response_message = cpp_response.choices[0].message.content

    cpp_code = cpp_response_message.replace("```cpp", "").replace("```", "").strip()

    with open("main.cpp", "w") as f:
        f.write(cpp_code)

    try:
        subprocess.run(
            ["clang++", "main.cpp", "-o", "main"],
            check=True
        )

        cpp_time_start = time.perf_counter()

        result = subprocess.run(
            ["./main"],
            capture_output=True,
            text=True,
            check=True
        )
        cpp_time_taken = time.perf_counter() - cpp_time_start
        print(f"C++ execution time: {cpp_time_taken:.6f} seconds")
        speedup = python_time / cpp_time_taken
        print(f"Speedup: {speedup:.2f}x")
        print("C++ Output:")
        print(result.stdout)
        performance = (
            f"Python Time: {python_time:.6f} sec\n"
            f"C++ Time: {cpp_time_taken:.6f} sec\n"
            f"Speedup: {speedup:.2f}x"
        )
    except subprocess.CalledProcessError as e:
        # This catches errors from clang++ or the execution itself
        print(f"Subprocess error: {e.stderr}")
        performance = f"C++ Error:\n{e.stderr}"
    except Exception as e:
        print(e)
        performance = f"Unexpected Error: {e}"
    return cpp_code, performance

with gr.Blocks() as ui:

    python_input = gr.Textbox(
        label="Python Code",
        lines=20
    )

    cpp_output = gr.Textbox(
        label="Generated C++",
        lines=20
    )

    performance_output = gr.Textbox(
        label="Performance",
        lines=4
    )

    convert_button = gr.Button("Convert Python → C++")

    convert_button.click(
        translate_python,
        inputs=python_input,
        outputs=[cpp_output, performance_output]
    )

ui.launch()