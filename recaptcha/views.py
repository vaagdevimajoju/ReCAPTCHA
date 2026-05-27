from django.shortcuts import render,redirect
from django.conf import settings
import requests
from .forms import StudetailsForm,ProductdetailForm
from recaptcha import models
from django.contrib import messages
def loginpage(request):
    if request.method == "POST":
        recaptcha_response = request.POST.get('g-recaptcha-response')

        # Check if user did not click captcha
        if not recaptcha_response:
            return render(request, 'loginpage.html', {
                'RECAPTCHA_PUBLIC_KEY': settings.RECAPTCHA_PUBLIC_KEY,
                'error': "Please complete the reCAPTCHA to continue."
            })

        # Verify with Google
        data = {
            'secret': settings.RECAPTCHA_PRIVATE_KEY,
            'response': recaptcha_response
        }
        verify = requests.post('https://www.google.com/recaptcha/api/siteverify', data=data)
        result = verify.json()

        # Debugging (check console)
        print("Recaptcha result:", result)

        if result.get('success'):
            # Redirect to your Lovable site
            return redirect("https://flux-port-suite.lovable.app")
        else:
            return render(request, 'loginpage.html', {
                'RECAPTCHA_PUBLIC_KEY': settings.RECAPTCHA_PUBLIC_KEY,
               # 'error': "Invalid reCAPTCHA. Try again."
            })

    return render(request, 'loginpage.html', {'RECAPTCHA_PUBLIC_KEY': settings.RECAPTCHA_PUBLIC_KEY})
def student(request):
    if request.method == 'POST':
        form = StudetailsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thankyou')
    else:
        form = StudetailsForm()
    return render(request, 'form.html', {'details': form})

def thankyou(request):
    return render(request, 'thankyou.html')
def upload_image(request):
    if request.method == 'POST':
        form = ProductdetailForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('thankyou')
    else:
        form = ProductdetailForm()
    return render(request, 'imageform.html', {'item': form})


def thankyou(request):
    return render(request, 'thankyou.html')
def allnames(request):
    items=models.Studetails.objects.all()
    return render(request,'names.html',{'items':items})
def images(request):
    item=models.Productdetail.objects.all()
    return render(request,'image.html',{'item':item})
def messaging(request):
    messages.info(request,"new features are coming soon")
    messages.success(request,"successfully logged in")
    messages.error(request,"login failure")
    messages.warning(request,"your balance will complete today")
    return render(request,'messagepage.html')           