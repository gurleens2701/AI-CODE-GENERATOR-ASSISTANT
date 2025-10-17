import gradio as gr
import openai
import pyperclip
import os


client = openai.OpenAI(api_key="")

def generate_code(query, language):
    """Generates high-quality, functional code based on the user query and selected language."""
    prompt = f"""
    You are a code generator. Given the following requirement:
    {query}
    Generate a working, production-ready piece of code in {language}. Ensure:
    - Code is clean, well-commented, and functional.
    - Include best practices for performance and security.
    - Provide a simple test case if applicable.
    """

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "system", "content": "You generate high-quality code for developers."},
                  {"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()

def generate_unit_tests(code, language):
    """Generates unit tests for the provided code."""
    prompt = f"""
    Given the following {language} code:
    {code}
    Generate unit tests using the best testing framework for {language}.
    Ensure tests cover edge cases and include assertions.
    """

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "system", "content": "You generate high-quality unit tests for developers."},
                  {"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()


def generate_documentation(code, language):
    """Generates documentation in the form of docstrings for classes and functions."""
    prompt = f"""
    Given the following {language} code:
    {code}
    Add detailed docstrings for all functions and classes. Ensure:
    - Parameters and return values are well-documented.
    - Docstrings follow standard conventions (e.g., Google style for Python).
    """

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "system", "content": "You generate high-quality documentation for developers."},
                  {"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()

def explain_code(code, language):
    prompt = f"Explain this {language} code in simple terms:\n{code}"
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "system", "content": "You generate high-quality explaination for generated code."},
                  {"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()
    

def copy_to_clipboard(code):
    """Copies the generated code to the clipboard."""
    pyperclip.copy(code)
    return "✅ Code copied to clipboard!"

def save_to_file(code, language):
    """Saves the generated code to a file with the correct extension."""
    extensions = {"python": "py", "javascript": "js", "html": "html", "java": "java", "c++": "cpp", "go": "go"}
    file_name = f"generated_code.{extensions.get(language, 'txt')}"

    with open(file_name, "w") as file:
        file.write(code)

    return f"✅ Code saved as {file_name}"

# Gradio UI
with gr.Blocks(theme=gr.themes.Default(), css="body { background-color: #1e1e1e; color: white; }") as ui:
    gr.Markdown("""# 🚀 AI Code Generator
    **Generate high-quality code, unit tests, and documentation with AI.**
    """)

    with gr.Row():
        query = gr.Textbox(label="Enter Code Requirements", placeholder="Create a REST API in Python", lines=3)
        language = gr.Dropdown(["python", "javascript", "java", "html", "c++", "go"], label="Select Language", value="python")


    generate_button = gr.Button("Generate Code")
    test_button = gr.Button("Generate Unit Tests")
    doc_button = gr.Button("Generate Documentation")
    explain_button = gr.Button("Explain Code")
    copy_button = gr.Button("Copy Code")
    save_button = gr.Button("Save Code")
    clear_button = gr.Button("Clear")

    output = gr.Code(label="Generated Code", language="python")
    unit_test_output = gr.Code(label="Generated Unit Tests", language="python")
    doc_output = gr.Code(label="Generated Documentation", language="python")
    explaincode_output = gr.Code(label="Code Explained", language="python")
    status = gr.Textbox(label="Status", interactive=False)

    def clear_inputs():
        return "", "", "", "", ""
    
    generate_button.click(generate_code, inputs=[query, language], outputs=output)
    test_button.click(generate_unit_tests, inputs=[output, language], outputs=unit_test_output)
    doc_button.click(generate_documentation, inputs=[output, language], outputs=doc_output)
    explain_button.click(explain_code, inputs=[output, language], outputs=explaincode_output)
    copy_button.click(copy_to_clipboard, inputs=[output], outputs=status)
    save_button.click(save_to_file, inputs=[output, language], outputs=status)
    clear_button.click(clear_inputs, inputs=[], outputs=[query, language, output, unit_test_output, doc_output])

ui.launch()
    
    




