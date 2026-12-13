from datetime import datetime

from django.core.files.storage import FileSystemStorage
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

# Create your views here.
from myapp.models import *


def login(request):
    return render(request,'logiinindex.html')

def login_post(request):
    username=request.POST['textfield']
    password=request.POST['textfield2']
    a=Login.objects.filter(username=username,password=password)
    if a.exists():
        b=Login.objects.get(username=username,password=password)
        request.session['lid']=b.id
        if b.type == 'admin':
            return HttpResponse(
                '''<script>alert('successfully logined');window.location='/myapp/adminhome/'</script>''')
        if b.type == 'doctor':
            return HttpResponse(
                '''<script>alert('successfully logined');window.location='/myapp/doc_home/'</script>''')
        else:
            return HttpResponse(
                '''<script>alert('invalid');window.location='/myapp/login/'</script>''')
    else:
        return HttpResponse('''<script>alert('invalid');window.location='/myapp/login/'</script>''')


def adminhome(request):
    return render(request,'admin/aindex.html')

def view_app_review(request):
    return render(request,'admin/view app review.html')

def view_app_review_post(request):
    From_date = request.POST['textfield']
    To_date = request.POST['textfield2']
    return HttpResponse(
        '''<script>alert('viewed successfully');window.location='/myapp/view_app_review/'</script>''')


def add_disease(request):
    return render(request,'admin/add disease.html')

def add_disease_post(request):
    Name=request.POST['textfield']
    photo=request.FILES['fileField']
    Description=request.POST['textfield2']

    from datetime import datetime
    date=datetime.now().strftime('%y%m%d-%H%M%S')+'.jpg'
    fs=FileSystemStorage()
    fs.save(date,photo)
    path=fs.url(date)

    obj=Disease()
    obj.Name=Name
    obj.photo=path
    obj.Description=Description
    obj.save()
    return HttpResponse('''<script>alert('added successfully');window.location='/myapp/add_disease/'</script>''')


def view_disease(request):
    obj = Disease.objects.all()
    return render(request,'admin/view disease.html',{'data':obj})

def view_disease_post(request):
    Name=request.POST['textfield']
    obj = Disease.objects.filter(Name__icontains=Name)
    return render(request,'admin/view disease.html',{'data':obj})




def add_symptoms(request):
    v=Disease.objects.all()
    return render(request,'admin/add symptoms.html',{'data':v})

def add_symptoms_post(request):
    Disease=request.POST['select']
    s=request.POST['textfield']

    obj=Symptom()
    obj.Symptom=s
    obj.DISEASE_id=Disease
    obj.save()
    return HttpResponse('''<script>alert('added successfully');window.location='/myapp/add_symptoms/'</script>''')


def view_symptom(request):
    obj = Symptom.objects.all()
    return render(request,'admin/view symptom.html',{'data':obj})


def view_symptom_post(request):
    name=request.POST['textfield']
    obj = Symptom.objects.filter(Symptom__icontains=name)
    return render(request,'admin/view symptom.html',{'data':obj})




def edit_symptoms(request,id):
    b=Symptom.objects.get(id=id)
    v=Disease.objects.all()
    return render(request,'admin/edit symptom.html',{'data':b,'data1':v})

def edit_symptoms_post(request):
    id=request.POST['id']

    disease=request.POST['select']
    Symptoms=request.POST['textfield']

    b= Symptom.objects.get(id=id)
    b. Symptom= Symptoms
    b.DISEASE_id=disease
    b.save()
    return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/view_symptom/'</script>''')


def delete_symptom(request,id):
    d=Symptom.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('deleted successfully');window.location='/myapp/view_symptom/'</script>''')


def edit_disease(request,id):
    b=Disease.objects.get(id=id)
    return render(request, 'admin/edit disease.html',{'data':b})

def edit_disease_post(request):
    Name=request.POST['textfield']
    id=request.POST['id']
    Description=request.POST['textfield2']
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        from datetime import datetime
        date = datetime.now().strftime('%y%m%d-%H%M%S') + '.jpg'
        fs = FileSystemStorage()
        fs.save(date, photo)
        path = fs.url(date)
        c=Disease.objects.get(id=id)
        c.photo=path
        c.save()
        return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/view_disease/'</script>''')

    c=Disease.objects.get(id=id)
    c.Name=Name
    c.Description=Description
    c.save()

    return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/view_disease/'</script>''')

def delete_disease(request,id):
    d=Disease.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('deleted successfully');window.location='/myapp/view_disease/'</script>''')


def view_approved_doctor(request):
    obj = Doctor.objects.filter(status='approved')
    return render(request,'admin/view approved doctor.html',{'data':obj})

def view_approvd_doctor_post(request):
    Name=request.POST['textfield']
    obj = Doctor.objects.filter(status='approved',Name__icontains=Name)
    return render(request, 'admin/view approved doctor.html', {'data': obj})


def view_doctor_approv_and_rejected(request):
    obj=Doctor.objects.filter(status='pending')
    return render(request, 'admin/view doctor approv and rejected.html',{'data':obj})

def view_doctor_approv_and_rejected_post(request):
    name=request.POST['textfield']
    obj = Doctor.objects.filter(status='pending',Name__icontains=name)
    return render(request, 'admin/view doctor approv and rejected.html', {'data': obj})

def approve_doctor(request,id):
    c=Doctor.objects.filter(LOGIN=id).update(status='approved')
    c1=Login.objects.filter(id=id).update(type='doctor')
    return HttpResponse('''<script>alert('approved');window.location='/myapp/view_doctor_approv_and_rejected/'</script>''')

def reject_doctor(request,id):
    c=Doctor.objects.filter(LOGIN=id).update(status='rejected')
    c1=Login.objects.filter(id=id).update(type='reject')
    return HttpResponse('''<script>alert('rejected');window.location='/myapp/view_doctor_approv_and_rejected/'</script>''')


def view_doctor_review(request):
    m=Doctorreview.objects.all()
    return render(request,'admin/view doctor review.html',{'data':m})

def view_doctor_review_post(request):
    From_date=request.POST['textfield']
    To_date=request.POST['textfield2']
    m=Doctorreview.objects.filter(Date__range=[From_date,To_date])
    return render(request,'admin/view doctor review.html',{'data':m})

def patient_review(request):
    z=Patientreview.objects.all()
    return render(request, 'admin/view_review_rating.html',{'data':z})

def patient_review_post(request):
    frm=request.POST['fdate']
    to=request.POST['tdate']
    z=Patientreview.objects.filter(Date__range=[frm,to])
    return render(request, 'admin/view_review_rating.html',{'data':z})


def view_feedback(request):
    a=Feedback.objects.all()
    return render(request,'admin/view feedback.html',{'data':a})


def view_feedback_post(request):
    From_date = request.POST['textfield2']
    To_date = request.POST['textfield']
    a = Feedback.objects.filter(Date__range=[From_date,To_date])
    return render(request,'admin/view feedback.html',{'data':a})


def view_rejected_doctor(request):
    obj = Doctor.objects.filter(status='rejected')
    return render(request,'admin/view rejected doctor.html',{'data':obj})

def view_rejected_doctor_post(request):
    name=request.POST['textfield']
    obj = Doctor.objects.filter(status='rejected',Name__icontains=name)
    return render(request, 'admin/view rejected doctor.html', {'data': obj})


def view_patient(request):
    return render(request, 'admin/view patient.html')

def view_patient_post(request):
    name=request.POST['textfield']
    return HttpResponse('''<script>alert('viewed successfully');window.location='/myapp/view_patient/'</script>''')


# -----------------------------------------------doctor---------------------------------------------------

def doc_register(request):
    return render(request, 'doctor/doc Registration.html')

def doc_register_post(request):
    Name = request.POST['textfield3']
    gender = request.POST['RadioGroup1']
    photo = request.FILES['fileField']
    email=request.POST['textfield']
    Age  = request.POST['textfield2']
    place= request.POST['textfield5']
    post = request.POST['textfield6']
    pin = request.POST['textfield7']
    district = request.POST['textfield8']
    phone=request.POST['textfield4']
    Specialization=request.POST['Specialization']
    password=request.POST['textfield9']
    Confirm_password=request.POST['textfield10']

    from datetime import datetime
    date = datetime.now().strftime('%y%m%d-%H%M%S') + '.jpg'
    fs = FileSystemStorage()
    fs.save(date, photo)
    path = fs.url(date)

    lobj=Login()
    lobj.username=email
    lobj.password=Confirm_password
    lobj.type='pending'
    lobj.save()

    if password == Confirm_password:
        obj=Doctor()
        obj.Name=Name
        obj.gender=gender
        obj.photo=path
        obj.email=email
        obj.place=place
        obj.post=post
        obj.pin=pin
        obj.district=district
        obj.Age=Age
        obj.phone=phone
        obj.Specialization=Specialization
        obj.status='pending'
        obj.LOGIN=lobj
        obj.save()
    return HttpResponse('''<script>alert('registered successfully');window.location='/myapp/login/'</script>''')

def doc_view_profile(request):
    a=Doctor.objects.get(LOGIN_id=request.session['lid'])
    return render(request, 'doctor/doc view profile.html',{'data':a})


def change_password(request):
    return render(request, 'doctor/change_password.html')


def change_password_post(request):
    old_password=request.POST['textfield']
    new_password=request.POST['textfield2']
    confirm_password=request.POST['textfield3']
    log=Login.objects.filter(id=request.session['lid'],password=old_password)
    if log.exists():
        log1 = Login.objects.get(password=old_password,id=request.session['lid'])
        if new_password==confirm_password:
            log1 = Login.objects.filter(password=old_password, id=request.session['lid']).update(password=confirm_password)
            return HttpResponse('''<script>alert('changed successfully');window.location='/myapp/login/'</script>''')
        else:
            return HttpResponse('''<script>alert('Password Mismatch');window.location='/myapp/change_password/'</script>''')
    else:
        return HttpResponse('''<script>alert('Please check current password');window.location='/myapp/change_password/'</script>''')


def doc_view_disease(request):
    obj = Disease.objects.all()
    return render(request,'doctor/doc view disease.html',{'data': obj})

def doc_view_disease_post(request):
    srch = request.POST['textfield']
    obj = Disease.objects.filter(Name__icontains=srch)
    return render(request,'doctor/doc view disease.html',{'data': obj})


def doctor_view_disease_search(request):
    search=request.POST['textfield2']
    res=Disease.objects.filter(Name__icontains=search)
    return render(request,'doctor/doc view disease.html',{'data':res})

def doc_add_schedule(request):
    return render(request,'doctor/doc add schedule.html')


def doc_add_schedule_post(request):
    date = request.POST['textfield']
    From_time = request.POST['textfield2']
    To_time = request.POST['textfield3']

    obj=Shedule()
    obj.Date=date
    obj.Fromtime=From_time
    obj.Totime=To_time
    obj.DOCTOR = Doctor.objects.get(LOGIN_id = request.session['lid'])
    obj.save()
    return HttpResponse('''<script>alert('sheduled');window.location='/myapp/doc_add_schedule/'</script>''')

def doc_view_shedule(request):
    from datetime import datetime

    obj=Shedule.objects.filter(DOCTOR__LOGIN_id=request.session['lid'],Date__gte=datetime.now().today())
    return render(request, 'doctor/doc view Schedule.html',{'data':obj})

def doc_view_shedule_post(request):
    To_date=request.POST['textfield2']
    From_date = request.POST['textfield']
    obj= Shedule.objects.filter(Date__range=[From_date,To_date])
    return render(request, 'doctor/doc view Schedule.html', {'data': obj})

def doc_edit_shedule(request,id):
     a = Shedule.objects.get(id=id)
     return render(request, 'doctor/doc edit schedule.html', {'data': a})


def doc_edit_shedule_post(request):
    id = request.POST['id']
    date = request.POST['textfield']
    From_time = request.POST['textfield2']
    To_time = request.POST['textfield3']
    a = Shedule.objects.get(id=id)
    a.Date = date
    a.Fromtime = From_time
    a.Totime = To_time
    a.save()
    return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/doc_view_shedule/'</script>''')



def doc_delete_shedule(request,id):
    d = Shedule.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('deleted successfully');window.location='/myapp/doc_view_shedule/'</script>''')


def doc_view_patient_appoinment(request):
    from datetime import datetime

    obj=Appoinment.objects.filter(SHEDULE__DOCTOR__LOGIN_id=request.session['lid'],SHEDULE__Date__gte=datetime.now().date())
    return render(request, 'doctor/doc view patient appointment.html',{'data':obj})


def doc_view_patient_appoinment_post(request):
    To_date = request.POST['textfield2']
    From_date = request.POST['textfield']
    obj = Appoinment.objects.filter(SHEDULE__DOCTOR__LOGIN_id=request.session['lid'],SHEDULE__Date__gte=datetime.now().date(),SHEDULE__Date__range=[From_date, To_date])
    return render(request, 'doctor/doc view patient appointment.html', {'data': obj})

def doc_chat_with_user(request):
    from datetime import datetime
    obj=Appoinment.objects.filter(SHEDULE__DOCTOR__LOGIN_id=request.session['lid'],Date__gte=datetime.now().date(),SHEDULE__Date=datetime.now().date())
    return render(request, 'doctor/chat with user.html',{'data':obj})



def doc_confirm(request,id):
    c = Appoinment.objects.filter(id=id).update(Status='confirm')
    return HttpResponse('''<script>alert('confirmed');window.location='/myapp/doc_view_patient_appoinment/'</script>''')



def doc_view_review_post(request):
    From_date = request.POST['textfield']
    To_date = request.POST['textfield2']
    m = Patientreview.objects.filter(Date__range=[From_date, To_date])
    return render(request, 'doctor/doc view review.html', {'data': m})


def doc_view_review(request):
    m=Patientreview.objects.all()
    return render(request,'doctor/doc view review.html', {'data': m})



def doc_home(request):
    return render(request, 'doctor/dindex.html')

def edit_profile(request):
    a=Doctor.objects.get(LOGIN_id=request.session['lid'])
    return render(request, 'doctor/edit profilen.html',{'data':a})

def edit_profile_post(request):
    Name = request.POST['textfield3']
    gender = request.POST['RadioGroup1']
    email = request.POST['textfield']
    Age = request.POST['textfield2']
    place = request.POST['textfield5']
    post = request.POST['textfield6']
    pin = request.POST['textfield7']
    district = request.POST['textfield8']
    phone = request.POST['textfield4']
    Specialization=request.POST['Specialization']
    a=Doctor.objects.get(LOGIN_id=request.session['lid'])

    if 'fileField' in request.FILES:
        photo = request.FILES['fileField']
        from datetime import datetime
        date = datetime.now().strftime('%y%m%d-%H%M%S') + '.jpg'
        fs = FileSystemStorage()
        fs.save(date, photo)
        path = fs.url(date)
        a.photo=path
        a.save()

    a.Name = Name
    a.gender = gender
    a.email = email
    a.place = place
    a.post = post
    a.pin = pin
    a.district = district
    a.Age = Age
    a.phone = phone
    a.Specialization=Specialization
    a.save()
    return HttpResponse('''<script>alert('edited successfully');window.location='/myapp/doc_view_profile/'</script>''')



####################

def patientsignup(request):
    photo=request.POST['photo']
    gender=request.POST['gender']
    Name=request.POST['Name']
    Email=request.POST['Email']
    Age=request.POST['Age']
    place=request.POST['place']
    post=request.POST['post']
    pin=request.POST['pin']
    District=request.POST['District']
    password=request.POST['password']
    confirmpassword=request.POST['confirmpassword']

    l=Login()
    l.username=Email
    l.password=confirmpassword
    l.type='patient'
    l.save()

    from datetime import datetime
    import base64
    date = datetime.now().strftime('%y%m%d-%H%M%S') + '.jpg'
    a=base64.b64decode(photo)
    fs = open('C:\\Users\\HP\\PycharmProjects\\skindisease\\media\\patient\\'+date,"wb")
    path='/media/patient/'+date
    fs.write(a)
    fs.close()

    a=Patient()
    a.Photo=path
    a.gender=gender
    a.Name=Name
    a.email=Email
    a.Age=Age
    a.Place=place
    a.post=post
    a.Pin=pin
    a.District=District
    a.LOGIN=l
    a.save()
    return JsonResponse({'status':'ok'})

def  patientlogin(request):
    username=request.POST['name']
    password=request.POST['password']

    print(username,password,"====")
    a=Login.objects.filter(username=username,password=password)
    if a.exists():
        b=Login.objects.get(username=username,password=password)
        lid=b.id
        if b.type == 'patient':
            return JsonResponse({'status': 'ok','lid':str(lid)})
        else:
            return JsonResponse({'status': 'no'})
    else:
        return JsonResponse({'status': 'no'})


def patientviewprofile(request):
    lid=request.POST['lid']
    a=Patient.objects.get(LOGIN_id=lid)
    return JsonResponse({'status':'ok',
                         'photo':a.Photo,
                         'gender':a.gender,
                         'Name':a.Name,
                         'Age':a.Age,
                         'place':a.Place,
                         'post':a.post,
                         'pin':a.Pin,
                         'District':a.District,
                         'email':a.email,

                         })

def patientviewdoctors(request):
    a=Doctor.objects.filter(status='approved')
    l=[]
    for i in a:
        l.append({"id":i.id,
                  "name":i.Name,
                  "gender":i.gender,
                  "email":i.email,
                  "age":i.Age,
                  "place":i.place,
                  "post":i. post,
                  "pin":i.pin,
                  "photo":i. photo,
                  "district":i.district,
                  "status":i.status,
                  "phone":i.phone,
                  "Specialization":i.Specialization,

                  })
    print(l)
    return JsonResponse({'status':'ok','data':l})
def patientviewdoctorsrec(request):
    res=request.POST['res']
    print(res)
    a=Doctor.objects.filter(status="approved",Specialization=res)
    l=[]
    for i in a:
        l.append({"id":i.id,
                  "name":i.Name,
                  "gender":i.gender,
                  "email":i.email,
                  "age":i.Age,
                  "place":i.place,
                  "post":i. post,
                  "pin":i.pin,
                  "photo":i. photo,
                  "district":i.district,
                  "status":i.status,
                  "phone":i.phone,
                  "Specialization":i.Specialization,
                  })
    print(l)
    return JsonResponse({'status':'ok','data':l})

# def  patientviewdoctorshedule(request):
#     did=request.POST['did']
#     a = Shedule.objects.filter(DOCTOR_id=did)
#
#     d = datetime.now().today()
#     dl =  []
#     if a.Date < d:
#
#         for j in a:
#             a = Shedule.objects.filter(DOCTOR_id=did)
#             dl.append("id": j.id)
#
#     l = []
#     for i in a:
#         l.append({"id": i.id,
#                   "fromtime": i.Fromtime,
#                   "totime": i.Totime,
#                   "date": i.Date,
#                   })
#
#
#     return JsonResponse({'status':'ok','data':l})


from datetime import datetime
from django.http import JsonResponse
from .models import Shedule  # Assuming your model is named Shedule


def patientviewdoctorshedule(request):
    did = request.POST['did']

    schedules = Shedule.objects.filter(DOCTOR_id=did,Date__gte=datetime.now().date())


    current_datetime = datetime.now()

    valid_schedules = []

    for schedule in schedules:
        #
        # schedule_datetime = datetime.combine(schedule.Date, schedule.Fromtime)
        #
        # if schedule_datetime >= current_datetime:
        valid_schedules.append({
            "id": schedule.id,
            "fromtime": schedule.Fromtime,
            "totime": schedule.Totime,
            "date": schedule.Date,
        })

    return JsonResponse({'status': 'ok', 'data': valid_schedules})


def  patientmakedoctorappoinment(request):
    lid= request.POST["lid"]
    sid= request.POST["sid"]

    ap = Appoinment.objects.filter(PATIENT__LOGIN_id=lid,SHEDULE_id = sid)
    if ap.exists():
        return JsonResponse({'status': 'booked'})
    else:
        a=Appoinment()
        a.PATIENT=Patient.objects.get(LOGIN_id=lid)
        a.SHEDULE_id=sid
        a.Date=datetime.now()
        a.Status="Pending"
        a.save()
        return JsonResponse({'status':'ok'})

def  patientpredictdiseasebyuploadphoto(request):
    return JsonResponse({'status':'ok'})
def  patientpredictdiseaseusingsymptom(request):
    return JsonResponse({'status':'ok'})
def  patientsendfeedback(request):
    feedback=request.POST['Feedback']
    lid=request.POST['lid']
    a=Feedback()
    a.PATIENT=Patient.objects.get(LOGIN_id=lid)
    a.Feedback=feedback
    a.Date=datetime.now()
    a.save()

    return JsonResponse({'status':'ok'})
def  patientsendviewdoctor(request):
    return JsonResponse({'status':'ok'})
def  patientsendreviews(request):
    Reviews=request.POST['Patientreview']
    Rating=request.POST['Rating']
    lid=request.POST['lid']

    a=Patientreview()
    a.PATIENT=Patient.objects.get(LOGIN_id=lid)
    a.Reviews=Reviews
    a.Date=datetime.now()
    a.Rating=Rating
    a.PATIENT=Patient.objects.get(LOGIN_id=lid)
    a.save()
    return JsonResponse({'status':'ok'})






def uploadphoto(request):

    file= request.FILES["file"]

    from datetime import datetime
    dt = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
    fs = FileSystemStorage()
    fs.save(dt, file)
    path = fs.url(dt)


    # Disable tensorflow compilation warnings
    # from tensorflow_core.contrib import slim
    import os
    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
    import tensorflow as tf

    result=""
    # image_path = sys.argv[1]
    # image_path="C:\\Users\\ELCOT-Lenovo\\Documents\\images\\sign_dataset\\test\\A\\color_0_0016"
    # Read the image_data
    image_data = tf.gfile.FastGFile(r"C:\\Users\\HP\PycharmProjects\skindisease\media\\"+dt, 'rb').read()

    # Loads label file, strips off carriage return
    label_lines = [line.rstrip() for line
                   in tf.gfile.GFile("C:\\Users\\HP\\PycharmProjects\\skindisease\\logs\\output_labels.txt")]

    # Unpersists graph from file
    with tf.gfile.FastGFile("C:\\Users\\HP\\PycharmProjects\\skindisease\\logs\\output_graph.pb", 'rb') as f:
        graph_def = tf.GraphDef()
        graph_def.ParseFromString(f.read())
        _ = tf.import_graph_def(graph_def, name='')
    from tensorflow.contrib import slim
    print(tf.summary)
    model_vars = tf.trainable_variables()
    slim.model_analyzer.analyze_vars(model_vars, print_info=True)

    with tf.Session() as sess:
        # Feed the image_data as input to the graph and get first prediction
        softmax_tensor = sess.graph.get_tensor_by_name('final_result:0')

        predictions = sess.run(softmax_tensor, \
                               {'DecodeJpeg/contents:0': image_data})

        # Sort to show labels of first prediction in order of confidence
        top_k = predictions[0].argsort()[-len(predictions[0]):][::-1]

        for node_id in top_k:
            human_string = label_lines[node_id]
            score = predictions[0][node_id]
            print('%s (score = %.5f)' % (human_string, score))

            result=human_string
            break


    print(result+"hello")
    if result=="acne":

        l=[" General Dermatology, Pediatric Dermatology,Dermatologic Surgery, Infectious Dermatology,Teledermatology,Immunodermatology, Dermatopathology,Cosmetic Dermatology,Mohs Surgery"]



        return  JsonResponse(
            {
                'status':'ok',
                'message': "Disease predicted is Acne "  "\nAcne is a skin condition caused by clogged pores, leading to pimples or blackheads. Treatment options include over-the-counter products like benzoyl peroxide and salicylic acid, prescription medications, and professional treatments such as chemical peels or laser therapy. A dermatologist can help determine the best solution for your acne. ",

            }
        )

    elif result=="acquired cold vrticaria":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Acquired Cold Urticaria "  "\nAcquired Cold Urticaria can be managed by taking antihistamines to reduce allergic reactions, avoiding exposure to cold air and water, steering clear of vigorous activities that could trigger symptoms, and keeping a diary to identify specific cold triggers."
            }
        )

    elif result=="actinic keratosis":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Actinic Keratosis"  "\nActinic Keratosis can be treated through methods like burning (electrosurgery), scraping (curettage), cutting (surgical excision), or freezing (cryotherapy) to remove affected skin cells. Topical treatments such as fluorouracil and imiquimod may also be used, with regular follow-up necessary to monitor for recurrence. "
            }
        )

    elif result=="alopecia":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Alopecia"  "\nAlopecia is a condition characterized by hair loss, which can occur due to factors like genetics, autoimmune diseases, or stress. Treatment options include topical medications like minoxidil, oral medications such as finasteride, corticosteroid injections, or light therapy, depending on the type and severity of hair loss. "
            }
        )

    elif result=="cutaneous horns":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Cutaneous Horns"  "\nCutaneous horns are hard, horn-like growths made of keratin that appear on the skin, often on sun-exposed areas. Treatment typically involves surgical removal to prevent complications, as they can sometimes be associated with underlying skin conditions, including actinic keratosis or skin cancer. Regular monitoring is recommended to check for any signs of malignancy. "
            }
        )

    elif result=="dandruff":

        print("how are you")


        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Dandruff"  "\nDandruff is a common scalp condition characterized by flaking of the skin on the scalp, often accompanied by itching. It can be treated with anti-dandruff shampoos containing ingredients like zinc pyrithione, selenium sulfide, or ketoconazole, and lifestyle changes such as reducing stress and improving scalp hygiene can also help manage symptoms. In more severe cases, a healthcare provider may recommend topical corticosteroids or other treatments. "
            }
        )

    elif result=="hidradenitis suppurativa hs":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Hidradenitis Suppurativa HS"  "\nHidradenitis Suppurativa (HS) is a chronic skin condition characterized by painful lumps, abscesses, and tunnels under the skin, typically in areas where skin rubs together, like the armpits, groin, or buttocks. Treatment includes antibiotics to control infections, anti-inflammatory medications, and biologic therapies for moderate to severe cases. In some instances, surgical drainage or removal of affected tissue may be necessary, along with lifestyle changes to reduce flare-ups. "
            }
        )

    elif result == "ichthyosis":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Ichthyosis "  "\nIchthyosis is a group of skin disorders characterized by dry, thickened, and scaly skin. Treatment typically involves moisturizing creams, ointments, and exfoliating agents to help manage symptoms. In more severe cases, topical retinoids or oral medications may be prescribed, and regular skin care routines, including bathing in lukewarm water and using mild soaps, can help prevent flare-ups. "
            }
        )

    elif result == "leg ulcer":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Leg Ulcer"  "\nA leg ulcer is a painful, open wound that usually forms on the lower leg and can result from poor circulation, venous insufficiency, or other underlying health conditions. Treatment includes proper wound care, compression therapy to improve circulation, antibiotics for infection, and addressing the root cause, such as managing diabetes or improving blood flow. In severe cases, surgical intervention may be necessary to promote healing or remove damaged tissue. "
            }
        )

    elif result == "melasma pregnancy mask":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Melasma(Pregnancy Mask)"  "\nMelasma, often called the pregnancy mask, is a skin condition characterized by dark, discolored patches on the face, typically triggered by hormonal changes. Treatment may include topical treatments like hydroquinone, sun protection, and avoiding triggers, but it often improves or resolves after pregnancy or hormonal changes. "
            }
        )

    elif result == "nail":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Nail"  "\nNail conditions can involve various issues such as fungal infections, ingrown nails, or nail disorders like psoriasis or yellowing. Treatment depends on the specific condition and may include antifungal medications, proper nail care, or addressing underlying health issues with the help of a healthcare provider. "
            }
        )

    elif result == "Pemphigus":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is " + result + "Pemphigus is a rare autoimmune disorder characterized by blistering of the skin and mucous membranes. Treatment typically involves systemic corticosteroids and immunosuppressive medications to control the immune response, along with wound care to manage blisters. Early diagnosis and treatment are essential to prevent complications. "
            }
        )

    elif result == "psoriasis":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Pemphigus" "\nPsoriasis is a chronic autoimmune condition that causes the rapid buildup of skin cells, leading to red, scaly patches on the skin. Treatment options include topical treatments like corticosteroids and vitamin D analogs, phototherapy, and systemic medications such as biologics or oral immunosuppressants for more severe cases. Regular skincare and avoiding triggers, like stress or infections, can help manage flare-ups. "
            }
        )

    elif result == "rosacea":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Rosacea"  "\nRosacea is a chronic skin condition that causes redness, visible blood vessels, and sometimes acne-like breakouts, typically on the face. Treatment often includes topical medications like metronidazole or azelaic acid, oral antibiotics, and lifestyle changes such as avoiding triggers like sun exposure or spicy foods. In some cases, laser therapy may be recommended for severe symptoms. "
            }
        )

    elif result == "scalp":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Scalp"  "\nScalp conditions can include dandruff, seborrheic dermatitis, scalp psoriasis, or fungal infections like ringworm. Treatment varies depending on the condition, but may include medicated shampoos, topical steroids, antifungal medications, or oral treatments to address inflammation or infection. Regular scalp hygiene and avoiding triggers can help manage symptoms and prevent flare-ups. "
            }
        )
    elif result == "shingles(herpes zoster":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Shingles(Herpes Zoster"  "\nShingles (Herpes Zoster) is a viral infection caused by the reactivation of the varicella-zoster virus, leading to a painful rash with blisters, often on one side of the body. Treatment typically involves antiviral medications to reduce the severity and duration of the infection, along with pain management using analgesics or nerve block medications. Vaccination can help prevent shingles, especially in older adults. "
            }
        )

    elif result == "skin cancer":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Skin Cancer"  "\nSkin cancer is a type of cancer that forms in the skin cells, with the most common types being basal cell carcinoma, squamous cell carcinoma, and melanoma. Treatment depends on the type and stage but may include surgical removal, radiation therapy, topical treatments, and immunotherapy. Early detection and regular skin checks are crucial for effective treatment and prevention. "
            }
        )

    elif result == "skin tags":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Skin Tags " "\nSkin tags are benign, soft, flesh-colored growths that typically appear in areas where skin rubs against skin or clothing. They are usually harmless and can be removed through methods like cryotherapy (freezing), excision, or cauterization if desired for cosmetic reasons or if they cause irritation. "
            }
        )

    elif result == "vasculitis":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Vasculitis"  "\nVasculitis is an inflammation of the blood vessels that can lead to vessel damage and impaired blood flow. Treatment typically involves corticosteroids and immunosuppressive drugs to reduce inflammation and control the underlying immune response. "
            }
        )

    elif result == "Vitiligo":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Vitiligo"  "\nVitiligo is a skin condition characterized by the loss of pigmentation, resulting in white patches on the skin. Treatment options include topical steroids, light therapy, and in some cases, depigmentation therapy, depending on the extent and location of the affected areas. "
            }
        )


    elif result == "Eczema":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Eczema "  "\nEczema (atopic dermatitis) is a chronic skin condition that causes dry, itchy, red, and inflamed patches, often triggered by allergens, irritants, or weather changes. It can appear on the face, hands, elbows, and knees, sometimes leading to cracking or oozing. Treatment includes moisturizers, steroid creams, and avoiding triggers to manage flare-ups. "
            }
        )

    elif result == "Melanoma":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Melanoma "  "\nMelanoma is a serious type of skin cancer that develops in melanocytes, the pigment-producing cells. It often appears as a new or changing mole with irregular borders, uneven color, and asymmetry. Early detection is crucial, as melanoma can spread quickly if left untreated. "
            }
        )


    elif result == "Atopic dermatitis":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Atopic dermatitis "  "\nAtopic dermatitis is a chronic skin condition that causes inflammation, dryness, itching, and redness. It is common in children but can affect people of all ages, often linked to allergies or a weakened skin barrier. Flare-ups can be triggered by irritants, stress, or environmental factors, requiring proper skincare and management. "

            }

        )

    elif result == "Basal cell carcinoma (BCC) ":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Basal cell carcinoma (BCC)  "  "\nBasal cell carcinoma (BCC) is the most common type of skin cancer, arising from the basal cells in the epidermis. It typically appears as a pearly or waxy bump, a flat scaly patch, or a sore that doesn’t heal. While BCC grows slowly and rarely spreads, early treatment is important to prevent tissue damage. "
            }
        )
    elif result == "Melanocytic nevi ":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Melanocytic nevi  "  "\nMelanocytic nevi, commonly known as moles, are benign growths of pigment-producing cells (melanocytes) in the skin. They can appear as small, dark brown, or flesh-colored spots and may be present from birth or develop over time. While usually harmless, changes in size, shape, or color should be monitored for signs of malignancy. "
            }
        )

    elif result == "Benign keratosis-like lesions (BKL) ":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Benign keratosis-like lesions (BKL) "  "\nBenign keratosis-like lesions (BKL) are non-cancerous skin growths that include conditions like seborrheic keratosis, solar lentigines, and lichen planus-like keratosis. They often appear as rough, scaly, or wart-like patches that can be tan, brown, or black. While harmless, they may resemble skin cancer, so any unusual changes should be evaluated by a dermatologist. "
            }
        )
    elif result == "Psoriasis Lichen Planus ":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Psoriasis Lichen Planus "  "\nPsoriasis and lichen planus are both inflammatory skin conditions, but they have distinct characteristics: Psoriasis causes red, scaly patches with silvery-white flakes, commonly found on the scalp, elbows, knees, and lower back. It is an autoimmune disorder that leads to rapid skin cell turnover.Lichen planus appears as flat, purplish, itchy bumps on the skin, often affecting the wrists, ankles, and sometimes the mouth. It is believed to be an immune-mediated reaction affecting the skin and mucous membranes. "
            }
        )
    elif result == "Seborrheic keratosis ":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Seborrheic keratosis "  "\n Seborrheic keratosis is a **common, benign skin growth** that appears as a rough, scaly, or waxy lesion. It can be tan, brown, or black and often looks like it’s stuck on the skin. While harmless, it may resemble skin cancer, so any sudden changes should be evaluated by a dermatologist. "
            }
        )
    elif result == "Tinea ringworm candidiasis ":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Tinea ringworm candidiasis "  "\n Tinea (Ringworm): A contagious fungal infection that causes red, scaly, ring-shaped rashes with a clear center. It can appear on the skin, scalp, feet (athlete’s foot), or nails. Candidiasis: A fungal infection caused by Candida yeast, affecting moist areas like the mouth (oral thrush), skin folds, genitals (yeast infection), or nails. It often presents as red, inflamed patches with a white coating or scaling. "
            }
        )
    elif result == "Warts molluscum":
        return JsonResponse(
            {
                'status': 'ok',
                'message': "Disease predicted is Warts molluscum"  "\n Warts: Caused by the human papillomavirus (HPV), warts are rough, raised, and can appear on hands, feet, or other areas. They may have tiny black dots (clotted blood vessels) and are contagious through skin contact. Molluscum Contagiosum: Caused by the molluscum contagiosum virus (MCV), it appears as smooth, dome-shaped, flesh-colored bumps with a central dimple. It spreads through direct contact and is common in children and immunocompromised individuals."
            }
        )


    # else:
    #
    #     return JsonResponse({'status':'mo'})

    return JsonResponse(
        {
            'status': 'ok',
            'message': result,

        })



def user_change_password_post(request):
    old_password=request.POST['o']
    new_password=request.POST['n']
    confirm_password=request.POST['c']
    lid=request.POST['lid']
    log=Login.objects.filter(id=lid,password=old_password)
    if log.exists():
        log1 = Login.objects.get(password=old_password,id=lid)
        if new_password==confirm_password:
            Login.objects.filter(password=old_password, id=lid).update(password=confirm_password)
            return JsonResponse(
                {
                    'status':'ok'
                }
            )
        else:
            return JsonResponse(
                {
                    'status': 'no'
                }
            )
    else:
        return JsonResponse(
            {
                'status': 'no'
            }
        )



def patienteditprofile(request):
    lid=request.POST['lid']
    photo=request.POST['photo']
    gender=request.POST['gender']
    Name=request.POST['name']
    Email=request.POST['email']
    Age=request.POST['dob']
    place=request.POST['place']
    post=request.POST['post']
    pin=request.POST['pin']
    District=request.POST['district']

    a = Patient.objects.get(LOGIN_id=lid)

    print("fsafdsfsdfdsds",photo)

    if len(photo)>1000:
        from datetime import datetime
        import base64
        date = datetime.now().strftime('%y%m%d-%H%M%S') + '.jpg'
        aa=base64.b64decode(photo)
        fs = open('C:\\Users\\HP\\PycharmProjects\\skindisease\\media\\patient\\'+date,"wb")
        path='/media/patient/'+date
        fs.write(aa)
        fs.close()
        print("heyyy",photo)


        a.photo=path


    a.gender=gender
    a.Name=Name
    a.email=Email
    a.Age=Age
    a.Place=place
    a.post=post
    a.Pin=pin
    a.District=District
    a.save()
    return JsonResponse({'status':'ok'})


def patient_view_bbookings(request):

    lid=request.POST["lid"]

    data= Appoinment.objects.filter(PATIENT__LOGIN_id=lid)

    li=[]


    for i in data:

        li.append(
            {
                'id':i.id,
                'status':i.Status,
                'date':i.SHEDULE.Date,
                'fromtime':i.SHEDULE.Fromtime,
                'totime':i.SHEDULE.Totime,
                'name':i.SHEDULE.DOCTOR.Name,
                'email':i.SHEDULE.DOCTOR.email,
                'photo':i.SHEDULE.DOCTOR.photo,
                'tolids':i.SHEDULE.DOCTOR.LOGIN.id,


            }
        )

    return  JsonResponse(
        {
            'status':'ok',
            'data':li
        }
    )





def patient_view_bbookings_Our_doctors(request):
    lid = request.POST["lid"]  # Patient's login ID

    # Fetch appointments for the given patient
    appointments = Appoinment.objects.filter(PATIENT__LOGIN_id=lid).select_related('SHEDULE__DOCTOR')

    # Create a dictionary to hold appointments grouped by doctor
    doctor_appointments = {}

    # Loop over appointments to group them by doctor
    for appointment in appointments:
        # Get the doctor for this appointment
        doctor = appointment.SHEDULE.DOCTOR

        print(doctor.Name)

        # If this doctor is not in the dictionary, add them
        if doctor not in doctor_appointments:
            doctor_appointments[doctor] = []

        # Append the appointment details to the list of this doctor
        doctor_appointments[doctor].append({
            'id': appointment.id,
            'status': appointment.Status,
            'date': appointment.SHEDULE.Date,
            'fromtime': appointment.SHEDULE.Fromtime,
            'totime': appointment.SHEDULE.Totime,
            'doctor_name': doctor.Name,
            'doctor_email': doctor.email,
            'doctor_photo': doctor.photo,
            'doctor_id': doctor.LOGIN.id
        })

    # Prepare a response with all the grouped appointments
    response_data = []

    # Loop through each doctor and their appointments
    for doctor, appointments in doctor_appointments.items():
        response_data.append({
            'doctor_name': doctor.Name,
            'doctor_email': doctor.email,
            'doctor_photo': doctor.photo,
            'date': doctor.Specialization,
            'tolids': doctor.LOGIN_id
        })

    return JsonResponse({
        'status': 'ok',
        'data': response_data
    })



def userviewchat(request):
    lid = request.POST['lid']
    tolid = request.POST['tolid']

    # d=request.POST['toid']

    # toid=Instructor.objects.get(pk=d).LOGIN_id    # toid=Instructor.objects.get(LOGIN_id=d)    toid = d
    a=[]
    msg=Chat.objects.filter(Q(FROM_id=lid, TO_id=tolid) | Q(FROM_id=tolid, TO_id=lid))
    for i in msg:
        a.append({"id":i.id,"message":i.Chat,"from":i.FROM.id,"to":i.TO_id,"date":i.Date,"time":i.Date})



    print(a,"a")
    return JsonResponse({'status': 'ok',"data":a})

def userinsertchat(request):
    lid = request.POST['lid']
    tolid = request.POST['tolid']

    print(lid,tolid,"lik")

    message=request.POST["message"]
    # d = request.POST['toid']
    msg=Chat()
    msg.Chat=message
    msg.FROM_id=lid
    msg.TO_id=tolid
    from datetime import datetime
    date = datetime.now().strftime("%Y-%m-%d")
    msg.Date = date

    msg.save()

    return JsonResponse({'status': 'ok'})



def user_view_diseases(request):
    data=Disease.objects.all()

    li=[]

    for i in data:
        li.append(
            {
                'id':i.id,
                'Name':i.Name,
                'photo':i.photo,
                'Description':i.Description,
            }
        )

    return JsonResponse(
        {
            'status':'ok',
            'data':li
        }
    )


def chat1(request, id):
    if request.session['lid']!='':
        request.session["userid"] = id

        request.session["new"] = id
        qry = Patient.objects.get(LOGIN_id=id)

        return render(request, "doctor/Chat.html", {'photo': qry.Photo, 'name': qry.Name, 'toid': id})
    else:
        return HttpResponse('''<script>alert('You are not Logined');window.location='/myapp/login/'</script>''')


def chat_view(request):

        fromid = request.session["lid"]
        toid = request.session["userid"]
        qry = Patient.objects.get(LOGIN_id=request.session["userid"])
        from django.db.models import Q
        res = Chat.objects.filter(Q(FROM_id=fromid, TO_id=toid) | Q(FROM_id=toid, TO_id=fromid))
        l = []
        for i in res:
            l.append({"id": i.id, "message": i.Chat, "to": i.TO_id, "date": i.Date, "from": i.FROM_id})

        return JsonResponse({'photo': qry.Photo, "data": l, 'name': qry.Name, 'toid': request.session["userid"]})
def chat_send(request, msg):

        lid = request.session["lid"]
        toid = request.session["userid"]
        message = msg

        import datetime
        d = datetime.datetime.now().date()
        chatobt = Chat()
        chatobt.Chat = message
        chatobt.TO_id = toid
        chatobt.FROM_id = lid
        chatobt.Date = d
        chatobt.save()


        return JsonResponse({"status": "ok"})


def user_add_diseases(request):
    a = request.POST['a']
    print(a)
    c=a.split(",")


    m=[]

    for i in c:
        try:
            m.append(int(i))
        except:
            pass
    print(m)
    from joblib import load

        # Load pre-trained model
    clf = load(str(r"C:\Users\HP\PycharmProjects\skindisease\savedmodels\random_forest.joblib"))
    result = clf.predict([m])
    print(f"Predicted Disease: {result}")

    return JsonResponse({'status': 'ok','l':result[0]})


