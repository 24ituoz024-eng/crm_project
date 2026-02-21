from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from .models import Lead, Client, ClientNote
from .models import Lead, Client, ClientNote, Task
from .forms import LeadForm
from django.views.generic import DetailView


# =========================
# DASHBOARD VIEW
# =========================
class DashboardView(LoginRequiredMixin, ListView):
    model = Lead
    template_name = 'crm/dashboard.html'
    context_object_name = 'leads'

    def get_queryset(self):
        # Show only active (not converted) leads on dashboard
        return Lead.objects.filter(is_converted=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['total_leads'] = Lead.objects.count()
        context['new_leads'] = Lead.objects.filter(status='New').count()
        context['contacted_leads'] = Lead.objects.filter(status='Contacted').count()
        context['converted_leads'] = Lead.objects.filter(status='Converted').count()

        return context


# =========================
# LEAD LIST VIEW
# =========================
class LeadListView(LoginRequiredMixin, ListView):
    model = Lead
    template_name = 'crm/lead_list.html'
    context_object_name = 'leads'

    def get_queryset(self):
        # Hide converted leads
        return Lead.objects.filter(is_converted=False)


# =========================
# CREATE LEAD
# =========================
class LeadCreateView(LoginRequiredMixin, CreateView):
    model = Lead
    form_class = LeadForm
    template_name = 'crm/lead_form.html'
    success_url = reverse_lazy('lead_list')


# =========================
# UPDATE LEAD
# =========================
class LeadUpdateView(LoginRequiredMixin, UpdateView):
    model = Lead
    form_class = LeadForm
    template_name = 'crm/lead_form.html'
    success_url = reverse_lazy('lead_list')


# =========================
# DELETE LEAD
# =========================
class LeadDeleteView(LoginRequiredMixin, DeleteView):
    model = Lead
    template_name = "crm/lead_confirm_delete.html"
    success_url = reverse_lazy('lead_list')


# =========================
# CONVERT LEAD TO CLIENT
# =========================
def convert_to_client(request, pk):
    lead = get_object_or_404(Lead, pk=pk)

    # Prevent double conversion
    if lead.is_converted:
        return redirect('lead_list')

    # Create client only if not exists
    Client.objects.get_or_create(
        email=lead.email,
        defaults={
            'name': lead.name,
            'phone': lead.phone,
            'status': 'Active'
        }
    )

    # Update lead properly
    lead.status = 'Converted'
    lead.is_converted = True
    lead.save()

    return redirect('lead_list')

# =========================
# CLIENT LIST VIEW
# =========================
class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    template_name = 'crm/client_list.html'
    context_object_name = 'clients'



# =========================
# CLIENT DETAIL VIEW
# =========================
class ClientDetailView(LoginRequiredMixin, DetailView):
    model = Client
    template_name = 'crm/client_detail.html'
    context_object_name = 'client'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['notes'] = self.object.notes.all()
        context['tasks'] = self.object.tasks.all()
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        # Handle Note Submission
        if 'note' in request.POST:
            note_text = request.POST.get('note')
            if note_text:
                ClientNote.objects.create(
                    client=self.object,
                    user=request.user,
                    note=note_text
                )

        # Handle Task Submission
        if 'task_title' in request.POST:
            title = request.POST.get('task_title')
            due_date = request.POST.get('due_date')

            if title and due_date:
                Task.objects.create(
                    client=self.object,
                    assigned_to=request.user,
                    title=title,
                    due_date=due_date
                )
        
        # Handle Task Completion
        if 'complete_task_id' in request.POST:
            task_id = request.POST.get('complete_task_id')
            Task.objects.filter(id=task_id).update(status='Completed')

        return redirect('client_detail', pk=self.object.pk)

