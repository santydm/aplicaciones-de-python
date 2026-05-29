#Importar modulos para manipular pdf y plantillas
import pdfkit
import jinja2
from datetime import datetime

client_name = "Santiago"
item1 = "Silla"
item2 = "Mesa"
item3 = "Libro"
today_date = datetime.today().strftime("%m-%d-%Y")
month = datetime.today().strftime("%B")


subtotal1 = 100.00
subtotal2 = 200.00
subtotal3 = 300.00

total = sum([subtotal1, subtotal2, subtotal3])

context = {
    "client_name": client_name,
    "item1": item1,
    "item2": item2,
    "item3": item3,
    "today_date": today_date,
    "month": month,
    "subtotal1": f'${subtotal1:.2f}',
    "subtotal2": f'${subtotal2:.2f}',
    "subtotal3": f'${subtotal3:.2f}',
    "total": f'${total:.2f}'
}

template_loader = jinja2.FileSystemLoader('./')
template_env = jinja2.Environment(loader=template_loader)

html_template = 'plantilla.html'
template = template_env.get_template(html_template)

output_text = template.render(context)

config = pdfkit.configuration(wkhtmltopdf=r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe")
output_pdf = input("Nombre PDF: ")
nombre_archivo = output_pdf + ".pdf"
pdfkit.from_string(output_text, nombre_archivo, configuration=config, css='style.css')