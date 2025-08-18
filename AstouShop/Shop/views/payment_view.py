from django.shortcuts import render , redirect, get_object_or_404
import stripe
from Shop.models.Order import Order
from django.http import JsonResponse
from Shop.services.payment_service import StripeService

def index(request, order_id):
  pass