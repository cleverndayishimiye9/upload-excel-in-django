from django.shortcuts import render

# Create your views here.
# excelapp/views.py
from django.shortcuts import render
from .forms import ExcelUploadForm
import openpyxl
from .models import Product

def upload_excel(request):
    if request.method == "POST":
        form = ExcelUploadForm(request.POST, request.FILES)
        if form.is_valid():
            excel_file = request.FILES['file']

            # Load the workbook
            wb = openpyxl.load_workbook(excel_file)
            worksheet = wb.active

            # Iterate through rows, assuming headers are in the first row
            for row in worksheet.iter_rows(min_row=2, values_only=True):
                name, price, quantity = row

                # Save to database
                Product.objects.create(
                    name=name,
                    price=price,
                    quantity=quantity
                )

         

    else:
        form = ExcelUploadForm()
    return render(request, 'excelapp/upload.html', {'form': form})

