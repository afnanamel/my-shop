from django.shortcuts import render, redirect
from sslcommerz_lib import SSLCOMMERZ
from django.views.decorators.csrf import csrf_exempt

# SSLCommerz credentials
settings = {
    'store_id': ' rongd689451d929faa',       # replace with your store_id
    'store_pass': 'rongd689451d929faa@ssl', # replace with your password
    'issandbox': True                  # False for live
}

def initiate_payment(request):
    sslcz = SSLCOMMERZ(settings)
    
    post_body = {}
    post_body['total_amount'] = 500.00
    post_body['currency'] = "BDT"
    post_body['tran_id'] = "TXN123456"  # unique transaction id
    post_body['success_url'] = "http://127.0.0.1:8000/payment/success/"
    post_body['fail_url'] = "http://127.0.0.1:8000/payment/fail/"
    post_body['cancel_url'] = "http://127.0.0.1:8000/payment/cancel/"
    post_body['emi_option'] = 0
    post_body['cus_name'] = "Test Customer"
    post_body['cus_email'] = "test@example.com"
    post_body['cus_phone'] = "01700000000"
    post_body['cus_add1'] = "Dhaka"
    post_body['cus_city'] = "Dhaka"
    post_body['cus_country'] = "Bangladesh"
    post_body['shipping_method'] = "NO"
    post_body['multi_card_name'] = ""
    post_body['num_of_item'] = 1
    post_body['product_name'] = "Test Product"
    post_body['product_category'] = "Test Category"
    post_body['product_profile'] = "general"

    response = sslcz.createSession(post_body)
    return redirect(response['GatewayPageURL'])

@csrf_exempt
def payment_success(request):
    return render(request, 'payment/success.html')

@csrf_exempt
def payment_fail(request):
    return render(request, 'payment/fail.html')

@csrf_exempt
def payment_cancel(request):
    return render(request, 'payment/cancel.html')
