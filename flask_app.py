from flask import Flask, render_template, request, send_file
from google import genai
import pdfkit
import os

app = Flask(__name__)
client = genai.Client(api_key="AIzaSyCwj7YotaYIZ-lrb1cxa5rUgyszOcgrE8k")

generated_recipe = ""   # store recipe for PDF


@app.route("/", methods=["GET", "POST"])
def home():
    global generated_recipe

    if request.method == "GET":
        return render_template("input.html")

    if request.method == "POST":
        coffee_name = request.form["coffee_name"]
        cups = request.form["cups"]
        coffee_type = request.form["coffee_type"]

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=f"""
                Give me a detailed recipe for {coffee_name} coffee.
                It should be made for {cups} cups.
                Type should be: {coffee_type}.
                Include:
                - Ingredients (scaled properly for {cups} cups)
                - Step-by-step method
                - Tips
                - Variations
                - Nutrition info
            """
        )

        generated_recipe = response.text

        return render_template(
            "result.html",
            coffee_name=coffee_name,
            cups=cups,
            coffee_type=coffee_type,
            recipe=generated_recipe
        )


@app.route("/download")
def download_pdf():
    global generated_recipe

    # Save the PDF
    pdf_file = "coffee_recipe.pdf"
    pdfkit.from_string(generated_recipe, pdf_file)

    return send_file(pdf_file, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)

