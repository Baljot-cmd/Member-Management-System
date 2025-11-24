from django.shortcuts import render, get_object_or_404, redirect
from .models import members
from .forms import form
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView, TemplateView
from django.urls import reverse_lazy
from django.contrib import messages

# Create your views here.

# def index(request):
#     mymembers = members.objects.all()
#     context = {'mymembers': mymembers}
#     return render(request, 'index.html', context)

# def create(request):
#     if request.method == 'POST':
#         info = form(request.POST)
#         if info.is_valid():
#             info.save()
#             return redirect('prepapp:index')
#     else:
#         info = form()
#     return render(request, 'create.html', {'info': info})
        
# def updateForm(request, pk):
#     item = get_object_or_404(members, pk=pk)
#     if request.method == 'POST':
#         items = form(request.POST, instance=item)
#         if items.is_valid():
#             items.save()
#             return redirect('prepapp:index')
#     else:
#         items = form(instance=item)
#     return render(request, 'update.html', {'items': items})
        
# def deleteForm(request, pk):
#     item = get_object_or_404(members, pk=pk)
#     if request.method == 'POST':
#         item.delete()
#         return redirect('prepapp:index')
#     return render(request, 'delete.html', {'item': item})

# def prep(request, id):
#     people = members.objects.get(id=id)
#     context = {'people': people}
#     return render(request, 'prep.html', context)

class memberIndex(ListView):
    model = members
    template_name = 'index.html'
    context_object_name = 'mymembers'
    paginate_by = 10

class memberCreate(CreateView):
    model = members
    form_class = form
    template_name = 'create.html'
    success_url = reverse_lazy('prepapp:success')

    # def form_valid(self, form):
    #     self.object = form.save()
    #     messages.success(self.request, f"Member '{self.object.firstname}' created successfully")
    #     context = {'delay_seconds':3,
    #                'redirect_url':self.success_url}
    #     return render(self.request,self.template_name,context)
    
    def form_valid(self, form):
        self.object = form.save()
        # messages.success(self.request,f"Member'{self.object.firstname}' Your data was submitted successfully!")
        messages.success(
            self.request,
            f"Member '{self.object.firstname}' was submitted successfully!"
        )
        return redirect('prepapp:success',pk=self.object.pk)

class success(TemplateView):
    model = members
    template_name = 'success.html'
    context_object_name = 'member'
    
class memberUpdate(UpdateView):
    model = members
    form_class = form
    template_name = 'update.html'
    success_url = reverse_lazy('prepapp:index')

class memberDelete(DeleteView):
    model = members
    template_name = 'delete.html'
    success_url = reverse_lazy('prepapp:index')

class memberPrep(DetailView):
    model = members
    template_name = 'prep.html'
    context_object_name = 'people'
    pk_url_kwarg = 'id'