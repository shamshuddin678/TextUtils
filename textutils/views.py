#  way1 if use optional checkbox themn use this way
from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    # return HttpResponse('<h2>Hello shamshuddin from Django</h2> <a href="https://github.com/shamshuddin678">Visit this</a>')
    return render(request,'index2.html')

def about(request):
    return HttpResponse('About Django')

details = {'name' : 'shamshu','place':'saudi'}

# def index(request):
#     return render(request,'index.html')
def analyze(request):
    djtext = request.POST.get('text', 'default')
    removepunc = request.POST.get('removepunc', 'off')
    fullcaps = request.POST.get('fullcaps', 'off')
    newlineremover = request.POST.get('newlineremover', 'off')
    extraspaceremover = request.POST.get('extraspaceremover', 'off')
    analyzed = djtext
    purpose = ""

    # Remove Punctuations
    if removepunc == 'on':
        purpose += "Remove Punctuations, "
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        temp = ""
        for char in analyzed:
            if char not in punctuations:
                temp += char
        analyzed = temp
    
    # Convert to Uppercase
    if fullcaps == 'on':
        purpose += "Upper Case, "
        analyzed = analyzed.upper()

    # Remove New Lines
    if newlineremover == 'on':
        purpose += "New Line Remover, "
        temp = ""
        for char in analyzed:
            if char != '\n' and char != '\r':
                temp += char
        analyzed = temp

    # Remove Extra Spaces
    if extraspaceremover == 'on':
        purpose += "Extra Space Remover, "
        temp = ""
        for index, char in enumerate(analyzed):
            if not (analyzed[index] == " " and analyzed[index:index+2] == "  "):
                temp += char
        analyzed = temp

    if (removepunc != 'on' and fullcaps != 'on' and newlineremover != 'on' and extraspaceremover != 'on'):
        return HttpResponse("<h2>Error Raising the you have not on the any switch to perform operation </h2>")

    params = {
        'purpose': purpose.rstrip(", "),
        'analyze_text': analyzed
    }
    return render(request, 'analyze.html', params)
    

# def analyze(request):
#     # get the text
#     djtext = request.GET.get('text','default')
#     # analyze the text
#     # print(djtext)
#     removepunc = request.GET.get('removepunc','off')
#     # print("removepunc =", removepunc)
#     fullcaps = request.GET.get('fullcaps','off')
#     # print("fullcaps =", fullcaps)
#     newlineremover = request.GET.get('newlineremover','off')
#     # print("newlineremover =", newlineremover)
#     extraspaceremover = request.GET.get('extraspaceremover','off')
#     if(removepunc == 'on'):
#         # print(removepunc)
#         # return HttpResponse('remove punc')
#         # analyzed = djtext
#         punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
#         analyzed = ""
#         for char in djtext:
#             if(char not in punctuations):
#                 analyzed += char
#         params = {'purpose' : 'Remove Punctuations','analyze_text' : analyzed}
#         return render(request,'analyze.html',params)
#     elif(fullcaps == 'on'):
#         analyzed = ""
#         for char in djtext:
#             analyzed = analyzed + char.upper()
#         params = {'purpose' : 'Chango to upper case','analyze_text' : analyzed}
#         return render(request,'analyze.html',params)
#     elif(newlineremover == 'on'):
#         analyzed = ""
#         for char in djtext:
#             if(char != '\n'):
#                 analyzed = analyzed + char
#         params = {'purpose' : 'New line remover','analyze_text' : analyzed}
#         return render(request,'analyze.html',params)
#     # here enumerate fuction : it returns the index + value
#     elif(extraspaceremover == 'on'):
#         analyzed = ""
#         for index, char in enumerate(djtext):
#             if not (djtext[index] == " " and djtext[index + 1:index + 2] == " "):
#                 analyzed += char.upper()
#         params = {'purpose': 'Extra space remover','analyze_text': analyzed}
#         return render(request, 'analyze.html', params)
#     else:
#         return HttpResponse('error')

# # def capfirst(request):
# #     return HttpResponse('capitalize first')

# # def newlineremove(request):
# #     return HttpResponse('new line remove')

# # def spaceremover(request):
# #     return HttpResponse("space remover <a href='/newlineremove'>Back</a>")

# # def charcount(request):
# #     return HttpResponse('char count')


#  way 2 if want to check the all work the checkboxes thwn use this code
# from django.http import HttpResponse
# from django.shortcuts import render

# def index(request):
#     return render(request,'index.html')

# def analyze(request):
#     # get the text
#     djtext = request.GET.get('text','default')
#     # analyze the text
#     removepunc = request.GET.get('removepunc','off')
#     # print("removepunc =", removepunc)
#     fullcaps = request.GET.get('fullcaps','off')
#     # print("fullcaps =", fullcaps)
#     newlineremover = request.GET.get('newlineremover','off')
#     # print("newlineremover =", newlineremover)
#     extraspaceremover = request.GET.get('extraspaceremover','off')
    
#     analyzed = djtext  # start with original

#     if(removepunc == 'on'):
#         punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
#         analyzed = ""
#         for char in djtext:
#             if(char not in punctuations):
#                 analyzed += char
#         djtext = analyzed  # update for next step

#     if(fullcaps == 'on'):
#         analyzed = djtext.upper()  # simple upper
#         djtext = analyzed  # update for next step

#     if(newlineremover == 'on'):
#         analyzed = ""
#         for char in djtext:
#             if(char != '\n'):
#                 analyzed = analyzed + char  # removed .upper()
#         djtext = analyzed

#     params = {'purpose' : 'Analyzed Text','analyze_text' : djtext}
#     return render(request,'analyze.html',params)