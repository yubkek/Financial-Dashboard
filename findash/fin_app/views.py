from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.template import loader
from django.utils import timezone
from datetime import timedelta
from .models import Transaction, Balance
from .forms import TransactionForm, BalanceForm
import json

# Create your views here.

def index(request):
    return HttpResponse("Hello, world. You're at the TIL index page.")

def view_home(request):
    # Handle transaction form submission
    if request.method == 'POST' and 'add_transaction' in request.POST:
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TransactionForm()
    
    balance = get_balance()
    spent = get_spent()
    gain = get_gain()
    total_pl = get_total_pl()
    recent_transactions = get_recent_transactions(5)
    
    context = {
        "name": "ELEC3609",
        "week": 3,
        "balance": balance,
        "spent": spent,
        "gain": gain,
        "total_pl": total_pl,
        "recent_transactions": recent_transactions,
        "form": form,
    }
    return render(request, 'home.html', context)

def get_balance():
    """Calculate balance from initial balance + transactions"""
    try:
        balance_obj = Balance.objects.first()
        if not balance_obj:
            return 0
        
        initial = balance_obj.amount
        all_transactions = Transaction.objects.all()
        
        # Add income, subtract expenses
        income = sum(t.amount for t in all_transactions if t.transaction_type == 'income')
        expenses = sum(t.amount for t in all_transactions if t.transaction_type == 'expense')
        
        return initial + income - expenses
    except:
        return 0

def get_spent(days=7):
    # Get total spent for the specified period
    period_ago = timezone.now() - timedelta(days=days)
    spent = Transaction.objects.filter(
        transaction_type='expense',
        date__gte=period_ago
    ).values_list('amount', flat=True)
    return sum(spent) if spent else 0

def get_gain(days=7):
    # Get total income for the specified period
    period_ago = timezone.now() - timedelta(days=days)
    gained = Transaction.objects.filter(
        transaction_type='income',
        date__gte=period_ago
    ).values_list('amount', flat=True)
    return sum(gained) if gained else 0

def get_total_pl(days=7):
    # Get profit/loss for the specified period
    period_ago = timezone.now() - timedelta(days=days)
    income = sum(Transaction.objects.filter(
        transaction_type='income',
        date__gte=period_ago
    ).values_list('amount', flat=True))
    expenses = sum(Transaction.objects.filter(
        transaction_type='expense',
        date__gte=period_ago
    ).values_list('amount', flat=True))
    return income - expenses

def get_recent_transactions(limit=5):
    # Get most recent transactions
    return Transaction.objects.all()[:limit]

def spent_view(request):
    spent = get_spent()
    return JsonResponse({'spent': float(spent)})

def gain_view(request):
    gain = get_gain()
    return JsonResponse({'gain': float(gain)})

def overview_view(request):
    all_transactions = Transaction.objects.all()
    income_total = sum(t.amount for t in all_transactions if t.transaction_type == 'income')
    expense_total = sum(t.amount for t in all_transactions if t.transaction_type == 'expense')
    
    return JsonResponse({
        'total_income': float(income_total),
        'total_expenses': float(expense_total),
        'balance': float(get_balance()),
    })

def recent_transactions_view(request):
    transactions = get_recent_transactions(10)
    trans_list = [
        {
            'description': t.description,
            'amount': float(t.amount),
            'type': t.transaction_type,
            'date': t.date.strftime('%Y-%m-%d %H:%M')
        }
        for t in transactions
    ]
    return JsonResponse({'transactions': trans_list})

def set_initial_balance(request):
    """Set the initial account balance"""
    if request.method == 'POST':
        form = BalanceForm(request.POST)
        if form.is_valid():
            # Delete existing balance and create new one
            Balance.objects.all().delete()
            form.save()
            return redirect('home')
    else:
        form = BalanceForm()
    
    context = {'form': form}
    return render(request, 'set_balance.html', context)