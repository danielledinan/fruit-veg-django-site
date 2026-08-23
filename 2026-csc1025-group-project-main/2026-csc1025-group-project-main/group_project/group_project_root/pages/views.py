from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.http import HttpResponseRedirect
from django.core.mail import send_mail, get_connection
from .further_info import FurtherInfoForm
from .models import Page, Reference
from datetime import date

def index(request, pagename=''):
	pagename = '/' + pagename
	pg = get_object_or_404(Page,permalink=pagename)
	t = date.today()
	month = t.strftime('%b')
	year = t.year
	context = {
		'title': pg.title,
		'content': pg.bodytext, 
		'last_updated': pg.update_date,
		'page_list': Page.objects.all(),
		'today': t,
		'time_of_year': f"It's {month} {year}",
		'references': pg.references.all(),
	}
	return render(request, 'pages/page.html', context)

def about(request):
    context = {
        'page_list': Page.objects.all(),
        'today': date.today(),
    }
    return render(request, 'pages/about.html', context)

def treasure(request, c1, c2, c3):
    try:
        r = int(c1) % 256
        g = int(c2) % 256
        b = int(c3) % 256
        valid = True

        r2 = b
        g2 = r
        b2 = g

        hex1 = '#{:02X}{:02X}{:02X}'.format(r, g, b)
        hex2 = '#{:02X}{:02X}{:02X}'.format(r2, g2, b2)

    except ValueError:
        valid = False
        r, g, b = 0, 0, 0
        r2, g2, b2 = 0, 0, 0
        hex1, hex2 = '#000000', '#000000'

    context = {
        'r': r, 'g': g, 'b': b,
        'r2': r2, 'g2': g2, 'b2': b2,
        'hex1': hex1,
        'hex2': hex2,
        'valid': valid,
        'page_list': Page.objects.all(),
        'today': date.today(),
    }
    return render(request, 'pages/treasure.html', context)

def custom404(request, exception):
	t = date.today()
	context = {
		'page_list': Page.objects.all(),
		'today': t
	}
	return render(request, 'pages/404.html', context, status=404)	

def references(request):
	t = date.today()
	context = {
		'page_list': Page.objects.all(),
		'today': t,
		'references': Reference.objects.all()
	}
	return render(request, 'pages/references.html', context)

def further_info(request):
    submitted = False
    if request.method == 'POST':
        form = FurtherInfoForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            con = get_connection('django.core.mail.backends.console.EmailBackend')
            send_mail(
                cd['topic'],
                cd['message'],
                cd.get('email', 'noreply@dcu.ie'),
                ['nutridecline@dcu.ie'],
                connection=con
            )
            return HttpResponseRedirect('/further_info?submitted=True')
    else:
        form = FurtherInfoForm()
        if 'submitted' in request.GET:
            submitted = True
    context = {
        'form': form,
        'page_list': Page.objects.all(),
        'submitted': submitted
    }
    return render(request, 'pages/further_info.html', context)