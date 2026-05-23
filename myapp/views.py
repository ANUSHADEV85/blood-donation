from datetime import datetime

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import Group,User
from django.http import JsonResponse
from django.shortcuts import render, redirect


# from .frequent_pattern import predict_frequent_doner

# Create your views here.
from django.views.decorators.csrf import csrf_exempt

from myapp.models import *

def logins(request):
    return render(request,'index.html')

@csrf_exempt
def login_post(request):
    if request.method =="POST":
        username = request.POST["textfield"]
        password = request.POST["textfield1"]

        user = authenticate(request, username=username,password=password)
        if user is not None:
            print("")
            if user.groups.filter(name="admin").exists():
                print("")
                login(request,user)
                return redirect("/myapp/adminhome/")
            elif user.groups.filter(name="Hospital").exists():
                # b=hospital_table.objects.filter(status="accepted",LOGIN_id=user.id)
                # if b is not None:
                login(request,user)
                return redirect('/myapp/hospitalhome/')
            elif user.groups.filter(name="Bloodbank").exists():
                print("")
                login(request,user)
                return redirect('/myapp/blood_bank_home/')
            else:
                messages.warning(request,"Invalid username or password")
                return redirect('/myapp/logins/')
        return render(request,"index.html")

@login_required(login_url='/myapp/logins/')
def adminhome(request):
    return render(request, 'admin1/admin_index.html')

#
# @login_required(login_url='/myapp/logins/')
# def add_orgen(request):
#     return render(request,'admin1/add orgen.html')
# @login_required(login_url='/myapp/logins/')
# def addorgenpost(request):
#     blood=request.POST['blood']
#     orgen=request.POST['orgen']
#     details = request.POST['details']
#
#     ob = organ_table()
#     ob.blood_group = blood
#     ob.organ = orgen
#     ob.type = 'orgen'
#     ob.details = details
#     ob.save()
#     return redirect("/myapp/manage_orgen/#ab")
#
#
#
# @login_required(login_url='/myapp/logins/')
# def manage_orgen(request):
#     var =organ_table.objects.all()
#     return render(request,'admin1/manage orgen.html',{'data':var})

@login_required(login_url='/myapp/logins/')
def deleteorfen(request,id):
    var =organ_table.objects.get(id=id)
    var.delete()
    return redirect("/myapp/manage_orgen/#ab")



@login_required(login_url='/myapp/logins/')
def send_reply(request,id):
    request.session['rid']=id
    return render(request,'admin1/send reply.html')

def send_reply_post(request):
    reply=request.POST['reply']
    complaint_table.objects.filter(id=request.session['rid']).update(reply=reply)

    return redirect('/myapp/view_complaint/')



def hospital_view_stock(request):
    ab=Blood_update_table.objects.all()
    return render(request,'Hospital/view bloodstock.html',{'data':ab})


@login_required(login_url='/myapp/logins/')
def verify_hospital(request):
    var=hospital_table.objects.all()
    return render(request,'admin1/verify hospital.html',{'data':var})



def accept_hospital(request,id):
    ab=hospital_table.objects.get(id=id)
    ab.status="accepted"
    ab.save()
    return redirect('/myapp/verify_hospital/')

def reject_hospital(request,id):
    ab=hospital_table.objects.get(id=id)
    ab.status="rejected"
    ab.save()
    return redirect('/myapp/verify_hospital/')


@login_required(login_url='/myapp/logins/')
def view_complaint(request):
    var = complaint_table.objects.all()
    return render(request,'admin1/view complaint.html',{'data':var})

#
# # def view_complaint(request):
# #     data = complaint_table.objects.all()
# #
# #     total_complaints = data.count()
# #     replied_count = data.exclude(reply__isnull=True).exclude(reply="").count()
# #
# #     return render(request, 'admin1/view complaint.html', {
# #         'data': data,
# #         'total_complaints': total_complaints,
# #         'replied_count': replied_count,
# #     })
# #
#
#
# def view_complaint(request):
#     data = complaint_table.objects.all()
#
#     total_complaints = data.count()
#
#     # count only rows where reply is NOT empty
#     replied_count = data.exclude(reply='').count()
#
#     return render(request, 'admin1/view complaint.html', {
#         'data': data,
#         'total_complaints': total_complaints,
#         'replied_count': replied_count,
#     })



@login_required(login_url='/myapp/logins/')
def view_feedback(request):
    var=feedback_table.objects.all()
    return render(request,'admin1/view feedback.html',{'data':var})


#=======================================================================================
#======================================HOSPITAL=========================================
#=======================================================================================
@login_required(login_url='/myapp/logins/')
def hospitalhome(request):
    return render(request, 'Hospital/hospital_index.html')
# @login_required(login_url='/myapp/logins/')
def Register(request):
    return render(request,'Hospital/Register.html')

# @login_required(login_url='/myapp/logins/')
def Register_POST(request):
    Name=request.POST['Name']
    Place=request.POST['Place']
    Post=request.POST['Post']
    Phone= request.POST['Phone']
    Email= request.POST['Email']
    Longitude= request.POST['Longitude']
    Latitude= request.POST['Latitude']
    Username = request.POST['Username']
    Password = request.POST['Password']
    ab=User.objects.create(username=Username,password=make_password( Password),email=Email,first_name=Name,last_name=" ")
    ab.save()
    ab.groups.add(Group.objects.get(name='Hospital'))

    ob =hospital_table()
    ob.LOGIN = ab
    ob.name = Name
    ob.place = Place
    ob. post=  Post
    ob.phone= Phone
    ob.email = Email
    ob.longititude= Longitude
    ob.latitude= Latitude
    ob.save()
    return redirect("/myapp/logins")



@login_required(login_url='/myapp/logins/')
def Add_patient(request):
    var =patient_table.objects.all()
    return render(request,'Hospital/Add_patient.html',{'data':var})
@login_required(login_url='/myapp/logins/')
def Add_patient_post(request):
    Name=request.POST['Name']
    Place=request.POST['Place']
    Phone =request.POST['Phone']
    Email = request.POST['Email']
    Age   = request.POST['Age']
    gender = request.POST['Gender']
    Blood = request.POST['blood_group']
    Organ_Type = request.POST['OrganType']
    Username = request.POST['Username']
    Password = request.POST['Password']

    ab = User.objects.create(username=Username, password=make_password(Password), email=Email, first_name=Name,
                             last_name=" ")
    ab.save()
    ab.groups.add(Group.objects.get(name='Patients'))

    ob=patient_table()
    ob.LOGIN = ab
    ob.name=Name
    ob.place=Place
    ob.phone=Phone
    ob.email=Email
    ob.age=Age
    ob.gender=gender
    ob.blood_group=Blood
    ob.organ_type=Organ_Type
    ob.Username=Username
    ob.hospial= hospital_table.objects.get(LOGIN__id=request.user.id)
    ob.Password= Password
    ob.save()
    return redirect("/myapp/Manage_patients_detials/#about")


@login_required(login_url='/myapp/logins/')
def edit_patient(request,id):
    request.session['id']=id
    ob=patient_table.objects.get(id=id)
    return render(request,'Hospital/edit_patient.html',{'data':ob})
@login_required(login_url='/myapp/logins/')
def  edit_patient_post(request):
    name = request.POST['Name']
    place = request.POST['Place']
    Phone = request.POST['Phone']
    Email = request.POST['Email']
    Age = request.POST['Age']
    Gender = request.POST['Gender']
    Blood = request.POST['bloodgroup']
    Type = request.POST['OrganType']

    ob=patient_table.objects.get(id=request.session['id'])

    ob.name = name
    ob.place = place
    ob.phone = Phone
    ob.email = Email
    ob.age = Age
    ob.gender = Gender
    ob.blood_group = Blood
    ob.organ_type=Type

    ob.save()
    return redirect("/myapp/Manage_patients_detials")


@login_required(login_url='/myapp/logins/')
def Blood(request):
    var =blood_bank_table.objects.all()
    return render(request, 'Hospital/Blood.html',{'data':var})
@login_required(login_url='/myapp/logins/')
def Blood_POST(request):
    Name = request.POST['Name']
    Place = request.POST['Place']
    Phone = request.POST['Phone']
    Email = request.POST['Email']
    longitude = request.POST['Latitude']
    latitude= request.POST['Longitude']
    Username = request.POST['username']
    Password = request.POST['Password']
    ab = User.objects.create(username=Username, password=make_password(Password), email=Email, first_name=Name, last_name=" ")
    ab.save()
    ab.groups.add(Group.objects.get(name='Bloodbank'))

    ob = blood_bank_table()
    ob.name = Name
    ob.hospital_id=hospital_table.objects.get(LOGIN=request.user.id)
    ob.place = Place
    ob.phone = Phone
    ob.email = Email
    ob.longititude= longitude
    ob.latitude= latitude
    ob.username = Username
    ob.password = Password
    ob.LOGIN=ab
    ob.save()
    return redirect("/myapp/View_blood_bank/")

@login_required(login_url='/myapp/logins/')
def View_blood_bank(request):
    var =blood_bank_table.objects.filter(hospital_id__LOGIN_id=request.user.id)
    return render(request, 'Hospital/view_blood_bank.html',{'data':var})
@login_required(login_url='/myapp/logins/')
def deletebloodbank(request,id):
    ob=blood_bank_table.objects.get(id=id)
    ob.delete()
    return redirect('/myapp/View_blood_bank/')
@login_required(login_url='/myapp/logins/')
def edit_bloodbank(request,id):
    ob=blood_bank_table.objects.get(id=id)
    request.session['eid']=id
    return render(request,'Hospital/edit_bloodbank.html',{'data':ob})
@login_required(login_url='/myapp/logins/')
def Edit_Blood_POST(request):
    Name = request.POST['Name']
    Place = request.POST['Place']
    Phone = request.POST['Phone']
    Email = request.POST['Email']
    longitude = request.POST['Latitude']
    latitude = request.POST['Longitude']
    ob = blood_bank_table.objects.get(id=request.session['eid'])
    ob.name = Name
    ob.hospital_id = hospital_table.objects.get(LOGIN=request.user.id)
    ob.place = Place
    ob.phone = Phone
    ob.email = Email
    ob.longititude = longitude
    ob.latitude = latitude
    ob.save()
    return redirect("/myapp/View_blood_bank/")

@login_required(login_url='/myapp/logins/')
def Details(request):
    var=organ_doner_details_table .objects.all()
    return render(request, 'Hospital/Details.html',{'data':var})
@login_required(login_url='/myapp/logins/')
def Manage_patients_detials(request):
    var =patient_table.objects.filter(hospial=hospital_table.objects.get(LOGIN__id=request.user.id))
    return render(request, 'Hospital/Manage_patients_detials.html',{'data':var})


@login_required(login_url='/myapp/logins/')
#
# def add_orgen_details(request):
#     var =patient_table.objects.all()
#     return render(request, 'Hospital/add orgen details.html',{'data':var})


def add_orgen_details(request):
    return render(request, 'Hospital/add orgen details.html')


#
# @login_required(login_url='/myapp/logins/')
# def add_orgen_details_POST(request):
#     name = request.POST['name']
#     age = request.POST['age']
#     gender = request.POST['gender']
#     blood_group = request.POST['blood_group']
#     phone = request.POST['phone']
#     email = request.POST['email']
#     organ_type = request.POST['organ_type']
#     ob = organ_doner_details_table()
#     ob.name =name
#     ob.hospital_id=hospital_table.objects.get(LOGIN=request.user.id)
#     ob.age = age
#     ob.gender = gender
#     ob.blood_group = blood_group
#     ob.phone = phone
#     ob.email = email
#     ob.organ_type = organ_type
#     ob.save()
#     return redirect("/myapp/Organ_donar_details/#about")

@login_required(login_url='/myapp/logins/')
def blood_request(request):
    return render(request,'Hospital/blood_request_page.html')

@login_required(login_url='/myapp/logins/')
# def blood_request_view(request):
#     blood_group=request.POST['blood_group']
#     details=request.POST['details']
#     blood_unit=request.POST['blood_unit']
#     ob=blood_request_table()
#     ob.details=details
#     ob.blood_group=blood_group
#     ob.blood_unit=blood_unit
#     ob.date=datetime.today()
#     ob.LOGIN_id=request.user.id
#     ob.status='pending'
#     ob.save()
#     return redirect('/myapp/View_blood_request/')

#
# def blood_request_view(request):
#     if request.method == "POST":
#         blood_group = request.POST['blood_group']
#         details = request.POST['details']
#         blood_unit = int(request.POST['blood_unit'])
#
#
#         stock = Blood_update_table.objects.filter(Blood_group=blood_group).first()
#
#         if not stock:
#             messages.warning(request, "Selected blood group is not available in stock.")
#             return redirect('/myapp/View_blood_request/#about')
#
#         if stock.countt < blood_unit or stock.countt <= 0:
#             messages.warning(request, "Insufficient blood stock for selected blood group.")
#             return redirect('/myapp/View_blood_request/#about')
#
#
#         ob = blood_request_table()
#         ob.details = details
#         ob.blood_group = blood_group
#         ob.blood_unit = blood_unit
#         ob.date = datetime.today()
#         ob.LOGIN_id = request.user.id
#         ob.status = 'pending'
#         ob.save()
#
#         messages.success(request, "Blood request submitted successfully.")
#         return redirect('/myapp/View_blood_request/#about')



def blood_request_view(request):
    if request.method == "POST":
        blood_group = request.POST['blood_group']
        details = request.POST['details']
        blood_unit = int(request.POST['blood_unit'])

        stock = Blood_update_table.objects.filter(Blood_group=blood_group).first()

        # default message
        stock_message = None

        if not stock:
            stock_message = "Blood currently unavailable for selected group."
        elif stock.countt < blood_unit or stock.countt <= 0:
            stock_message = "Insufficient blood stock. Your request is saved."

        # ✅ Request ALWAYS saved
        ob = blood_request_table()
        ob.details = details
        ob.blood_group = blood_group
        ob.blood_unit = blood_unit
        ob.date = datetime.today()
        ob.LOGIN_id = request.user.id
        ob.status = 'pending'
        ob.save()

        # ✅ Message handling
        if stock_message:
            messages.warning(request, stock_message)
        else:
            messages.success(request, "Blood request submitted successfully.")

        return redirect('/myapp/View_blood_request/#about')




@login_required(login_url='/myapp/logins/')
# def Organ_donar_details(request):
#      var = organ_doner_details_table.objects.all()
#      return render(request, 'Hospital/organ_donar_details.html', {'data': var})


def stock_update(request):
    return render(request,'blood bank/updatecount.html')

# def stock_update_post(request):
#     blood_group=request.POST['blood']
#     countt=request.POST['number']
#     ab=Blood_update_table()
#     ab.Blood_group=blood_group
#     ab.countt=countt
#     ab.save()
#     return redirect('/myapp/view_stock_update/')


# from django.contrib import messages


def stock_update_post(request):
    if request.method == "POST":
        blood_group = request.POST.get('blood')
        countt = request.POST.get('number')

        if not blood_group or not countt:
            messages.error(request, "Blood group and number are required.")
            return redirect('/myapp/view_stock_update/')

        # Check if any records with this blood group exist
        qs = Blood_update_table.objects.filter(Blood_group=blood_group)

        if qs.exists():
            # Update all matching records
            qs.update(countt=countt)
            messages.warning(request, f"Blood group {blood_group} already exists. Stock updated.")
        else:
            # Create new record if it doesn't exist
            Blood_update_table.objects.create(Blood_group=blood_group, countt=countt)
            messages.success(request, "Blood group added successfully.")

        return redirect('/myapp/view_stock_update/')
    else:
        messages.error(request, "Invalid request method.")
        return redirect('/myapp/view_stock_update/')






def view_stock_update(request):
    ab=Blood_update_table.objects.all()
    return render(request,'blood bank/view bloodstock.html', {'data': ab})


def update_blood(request,id):
    request.session['id']=id
    ab=Blood_update_table.objects.get(id=id)
    return render(request,'blood bank/bloodstockupdate.html',{'data':ab})


def update_blood_post(request):
    Blood_group=request.POST['blood']
    countt=request.POST['number']
    ab=Blood_update_table.objects.get(id=request.session['id'])
    ab.Blood_group=Blood_group
    ab.countt=countt
    ab.save()
    return redirect('/myapp/view_stock_update/')





# @login_required(login_url='/myapp/logins/')
# def my_organ_donors(request):
#     l=[]
#     ob=organ_doner_details_table.objects.exclude(HOSPITAL__LOGIN__id=request.user.id)
#     if ob.exists():
#
#         for i in ob:
#             l.append({
#                 'id':i.id,
#                 'name':i.name,
#                 'age':i.age,
#                 'gender':i.gender,
#                 'blood_group':i.blood_group,
#                 'phone':i.phone,
#                 'email':i.email,
#                 'organ_type':i.organ_type,
#                 'status':i.status
#
#             })
#     elif organ_doner_details_table.objects.filter(HOSPITAL__LOGIN__id=request.user.id):
#
#         for i in ob:
#             req=orgen_request_table.objects.get(donar_id=i.id)
#             l.append({
#                 'id': i.id,
#                 'name': i.name,
#                 'age': i.age,
#                 'gender': i.gender,
#                 'blood_group': i.blood_group,
#                 'phone': i.phone,
#                 'email': i.email,
#                 'organ_type': i.organ_type,
#                 'status':req
#
#             })
#
#     return render(request,'Hospital/view my organ donors.html',{'data':l})


@login_required(login_url='/myapp/logins/')


# def my_organ_donors(request):
#     l = []
#     # Donors not from this hospital
#     ob_excluded = organ_doner_details_table.objects.exclude(HOSPITAL__LOGIN__id=request.user.id)
#     # Donors from this hospital
#     ob_included = organ_doner_details_table.objects.filter(HOSPITAL__LOGIN__id=request.user.id)
#
#     for i in ob_excluded:
#         # For excluded donors, only request button should show
#         l.append({
#             'id': i.id,
#             'name': i.name,
#             'age': i.age,
#             'gender': i.gender,
#             'blood_group': i.blood_group,
#             'phone': i.phone,
#             'email': i.email,
#             'organ_type': i.organ_type,
#             'can_edit': False  # cannot edit or delete
#         })
#
#     for i in ob_included:
#         # For included donors, show edit/delete, no request
#         l.append({
#             'id': i.id,
#             'name': i.name,
#             'age': i.age,
#             'gender': i.gender,
#             'blood_group': i.blood_group,
#             'phone': i.phone,
#             'email': i.email,
#             'organ_type': i.organ_type,
#             'can_edit': True  # can edit or delete
#         })
#
#     return render(request, 'Hospital/view my organ donors.html', {'data': l})

#
# @login_required(login_url='/myapp/logins/')
# def my_organ_donors(request):
#     l = []
#
#     # current hospital
#     my_hospital = hospital_table.objects.get(LOGIN__id=request.user.id)
#
#     donors = organ_doner_details_table.objects.all()
#
#     for i in donors:
#         # donor belongs to same hospital
#         if i.HOSPITAL == my_hospital:
#             l.append({
#                 'id': i.id,
#                 'name': i.name,
#                 'age': i.age,
#                 'gender': i.gender,
#                 'blood_group': i.blood_group,
#                 'phone': i.phone,
#                 'email': i.email,
#                 'organ_type': i.organ_type,
#                 'can_edit': True,
#                 'can_request': False
#             })
#         else:
#             # check if request already sent
#             request_exists = orgen_request_table.objects.filter(donar=i,hospital=my_hospital).exists()
#
#             l.append({
#                 'id': i.id,
#                 'name': i.name,
#                 'age': i.age,
#                 'gender': i.gender,
#                 'blood_group': i.blood_group,
#                 'phone': i.phone,
#                 'email': i.email,
#                 'organ_type': i.organ_type,
#                 'can_edit': False,
#                 'can_request': not request_exists  # 🔑 hide if already requested
#             })
#
#     return render(request, 'Hospital/view my organ donors.html', {'data': l})



@login_required(login_url='/myapp/logins/')

def my_organ_donors(request):
    l = []
    my_hospital = hospital_table.objects.get(LOGIN=request.user)

    ob_excluded = organ_doner_details_table.objects.exclude(HOSPITAL__LOGIN__id=request.user.id)

    ob_included = organ_doner_details_table.objects.filter(HOSPITAL__LOGIN__id=request.user.id)

    for i in ob_excluded:
        req = orgen_request_table.objects.filter(donar=i,hospital=my_hospital).first()

        l.append({
            'id': i.id,
            'name': i.name,
            'age': i.age,
            'gender': i.gender,
            'blood_group': i.blood_group,
            'phone': i.phone,
            'email': i.email,
            'organ_type': i.organ_type,
            'can_edit': False,
            'status': req.status if req else None
        })
    for i in ob_included:
        l.append({
            'id': i.id,
            'name': i.name,
            'age': i.age,
            'gender': i.gender,
            'blood_group': i.blood_group,
            'phone': i.phone,
            'email': i.email,
            'organ_type': i.organ_type,
            'can_edit': True,
            'status': None
        })

    return render(request, 'Hospital/view my organ donors.html', {'data': l})






#


def sendrequestorgan_get(request,id):
    request.session['id'] = id
    ab=patient_table.objects.all()
    return render(request,'Hospital/organrequest.html',{'data':ab})


def sendrequestorgen(request):
    donar=request.session['id']
    patient=request.POST['patient']
    requestt=request.POST['request']

    ab=orgen_request_table()
    ab.hospital=hospital_table.objects.get(LOGIN_id=request.user.id)
    ab.donar=organ_doner_details_table.objects.get(id=donar)
    ab.date=datetime.today().now()
    ab.requestt=requestt
    ab.PATIENT=patient_table.objects.get(id=patient)
    ab.status="pending"
    ab.save()
    return redirect('/myapp/vieworgenrequest/#about')


def vieworgenrequest(req):
    ab=orgen_request_table.objects.all()
    return render(req,'Hospital/View_organ_request_status.html',{'data':ab})
#
# def viewneworgandoner(request):
#     ab=organ_doner_details_table.objects.exclude(HOSPITAL__LOGIN_id=request.user.id)
#     return render(request,'Hospital/viewdonernew.html',{'data':ab})
#

@login_required(login_url='/myapp/logins/')

def View_blood_request(request):
    var = blood_request_table.objects.filter(LOGIN_id=request.user.id)
    return render(request, 'Hospital/View_blood_request.html',{'data':var})

#
# @login_required(login_url='/myapp/logins/')
# def View_matching_organ_details(request):
#     var =organ_table.objects.all()
#     return render(request, 'Hospital/View_matching_organ_details.html',{'data':var})


@login_required(login_url='/myapp/logins/')
def View_organ_request(request):
    var =orgen_request_table.objects.filter(hospital__LOGIN__id=request.user.id)
    return render(request, 'Hospital/View_organ_request_status.html',{'data':var})









@login_required(login_url='/myapp/logins/')
def view_request_status(request):
    var = orgen_request_table.objects.all()
    return render(request, 'Hospital/View_request_status.html',{'data':var})


@login_required(login_url='/myapp/logins/')
def View_other_organ_request(request):
    ob = orgen_request_table.objects.exclude(hospital__LOGIN__id=request.user.id)
    return render(request,'Hospital/other_hospital_organ_request.html',{'data':ob})
@login_required(login_url='/myapp/logins/')
def AcceptRequest(request,id):
    ob=orgen_request_table.objects.get(id=id)
    ob.status='Accepted'
    ob.save()
    return redirect('/myapp/View_other_organ_request/')
@login_required(login_url='/myapp/logins/')
def RejectRequest(request,id):
    ob=orgen_request_table.objects.get(id=id)
    ob.status='Rejected'
    ob.save()
    return redirect('/myapp/View_other_organ_request/')

@login_required(login_url='/myapp/logins/')
def add_organ_donor_post(request):
    name=request.POST['name']
    age=request.POST['age']
    gender=request.POST['gender']
    bgroup=request.POST['blood_group']
    phone=request.POST['phone']
    email=request.POST['email']
    orga_type=request.POST['organ_type']
    ob=organ_doner_details_table()
    ob.name=name
    ob.email=email
    ob.age=age
    ob.phone=phone
    ob.blood_group=bgroup
    ob.organ_type=orga_type
    ob.gender=gender
    ob.HOSPITAL=hospital_table.objects.get(LOGIN__id=request.user.id)
    ob.save()
    return redirect('/myapp/my_organ_donors/#about')
@login_required(login_url='/myapp/logins/')
def delete_donor_details(request,id):
    ob=organ_doner_details_table.objects.get(id=id)
    ob.delete()
    return redirect('/myapp/my_organ_donors/')
@login_required(login_url='/myapp/logins/')
def edit_donor(request,id):
    ob=organ_doner_details_table.objects.get(id=id)
    request.session['eid']=id
    return render(request,'Hospital/edit orgen details.html',{'data':ob})

@login_required(login_url='/myapp/logins/')
def edit_donor_post(request):
    name = request.POST['name']
    age = request.POST['age']
    gender = request.POST['gender']
    bgroup = request.POST['blood_group']
    phone = request.POST['phone']
    email = request.POST['email']
    orga_type = request.POST['organ_type']
    ob = organ_doner_details_table.objects.get(id=request.session['eid'])
    ob.name = name
    ob.email = email
    ob.age = age
    ob.phone = phone
    ob.blood_group = bgroup
    ob.organ_type = orga_type
    ob.gender = gender
    ob.HOSPITAL = hospital_table.objects.get(LOGIN__id=request.user.id)
    ob.save()
    return redirect('/myapp/my_organ_donors/#about')
@login_required(login_url='/myapp/logins/')
def matching_organ(request):
    ob=patient_table.objects.filter(hospial__LOGIN__id=request.user.id)
    return render(request,'Hospital/matching_patient.html',{'data':ob})

@login_required(login_url='/myapp/logins/')
def hs_view_other_hs_matchin_orgon(request,blood_group,organ_type,age):
    var=organ_doner_details_table.objects.filter(blood_group=blood_group,organ_type=organ_type,age=age)
    print(var,'===================')
    return render(request,'Hospital/hospital_view_others_hospital_matchin_orgon.html',{'data':var})




@login_required(login_url='/myapp/logins/')
def sent_request(request,id):
    var =patient_table.objects.filter(hospial__LOGIN_id=request.user.id)
    bb=organ_doner_details_table.objects.get(id=id)

    if request.method == 'POST':
        requests=request.POST['request']
        patient=request.POST['patient']

        aa=orgen_request_table()
        aa.donar=organ_doner_details_table.objects.get(id=id)
        aa.PATIENT=patient_table.objects.get(id=patient)
        aa.request=requests
        aa.date=datetime.now().today().date()
        aa.hospital=hospital_table.objects.get(LOGIN_id=request.user.id)
        aa.status='pending'
        aa.save()
        return redirect('/myapp/matching_organ/')
    return render(request, 'Hospital/REquest.html',{'data':var})




@login_required(login_url='/myapp/logins/')
def delete_patient(request,id):
    ob=patient_table.objects.get(id=id)
    ob.delete()
    return redirect('/myapp/Manage_patients_detials/')

@login_required(login_url='/myapp/logins/')
def matchingorgandonor(request,group,type):
    ob=organ_doner_details_table.objects.filter(blood_group=group,organ_type=type)
    return render(request,'Hospital/View_matching_organ_details.html',{'data':ob})

@login_required(login_url='/myapp/logins/')
# def requestOrgan(request):
def blood_bank_home(request):
    return render(request,'blood bank/blood_bank_home.html')

@login_required(login_url='/myapp/logins/')
# def viewBloodRequest(request):
#     ob=blood_request_table.objects.all()
#     return render(request,'blood bank/view request.html',{'data':ob})



def viewBloodRequest(request):
    k=hospital_table.objects.all()
    ii=[]
    for i in k:
        ii.append(i.LOGIN.id)
    ob = blood_request_table.objects.filter(LOGIN__id__in=ii)

    for i in ob:
        blood = Blood_update_table.objects.filter(
            Blood_group=i.blood_group
        ).first()

        i.available_count = blood.countt if blood else 0

        return render(
            request,
            'blood bank/view request.html',
            {'data': ob}
        )



@login_required(login_url='/myapp/logins/')
#
# def AcceptBloodRequest(request,id):
#     ob=blood_request_table.objects.get(id=id)
#     ob.status='Accepted'
#     ob.date=datetime.today()
#     ob.save()
#     return redirect('/myapp/viewBloodRequest/')



def AcceptBloodRequest(request, id):
    req = blood_request_table.objects.get(id=id)

    stock = Blood_update_table.objects.filter(
        Blood_group=req.blood_group
    ).first()

    required_units = int(req.blood_unit)

    if stock and stock.countt >= required_units:
        stock.countt -= required_units
        stock.save()

        req.status = 'Accepted'
        req.date = datetime.today()
        req.save()
    else:
        req.status = 'Rejected'
        req.save()

    return redirect('/myapp/viewBloodRequest/')


#
# from django.db.models import Count
# from django.shortcuts import render
# from .models import blood_response_table

# def viewBloodRequestsAndFrequentDonors(request):
#
#     donors = (
#         blood_response_table.objects
#         .values('LOGIN__id', 'LOGIN__username')
#         .annotate(total_donations=Count('id'))
#         .filter(total_donations__gt=1)
#         .order_by('-total_donations')
#     )
#
#     return render(
#         request,
#         'blood bank/view_request_with_donors.html',
#         {
#             'frequent_donors': donors
#         }
#     )





def viewBloodRequestsAndFrequentDonors(request):
    # Get donors who have donated more than once
    donors = (
        blood_response_table.objects
        .values('LOGIN__id', 'LOGIN__username')
        .annotate(
            total_donations=Count('id'),
            first_donation_date=Min('date'),
            last_donation_date=Max('date')
        )
        .filter(total_donations__gt=1)
        .order_by('-total_donations')
    )

    # Optional: calculate average days between request and donation for each donor
    donor_list = []
    for donor in donors:
        # Fetch all responses for this donor
        responses = blood_response_table.objects.filter(LOGIN_id=donor['LOGIN__id'])
        total_days = 0
        for r in responses:
            total_days += (r.date - r.REQUEST.date).days
        avg_days = total_days / donor['total_donations'] if donor['total_donations'] > 0 else 0

        donor_list.append({
            'id': donor['LOGIN__id'],
            'username': donor['LOGIN__username'],
            'total_donations': donor['total_donations'],
            'first_donation_date': donor['first_donation_date'],
            'last_donation_date': donor['last_donation_date'],
            'avg_days_to_donate': round(avg_days, 1)
        })

    return render(
        request,
        'blood bank/view_request_with_donors.html',
        {
            'frequent_donors': donor_list
        }
    )




@login_required(login_url='/myapp/logins/')
def RejectBloodRequest(request,id):
    ob=blood_request_table.objects.get(id=id)
    ob.status='Rejected'
    ob.save()
    return redirect('/myapp/viewBloodRequest/')


@login_required(login_url='/myapp/logins/')
def ViewResponse(request):
    ob=blood_request_table.objects.filter(status='Accepted')
    return render(request,'blood bank/view response.html',{'data':ob})

def LogOut(request):
    logout(request)
    return redirect('/myapp/logins/')


############flutter###############


def LoginPostFlutter(request):
    username = request.POST["username"]
    password = request.POST["password"]
    user = authenticate( username=username, password=password)
    if user is not None:
        if user.groups.filter(name="Patients").exists():
            login(request, user)
            return JsonResponse({'status':'ok','lid':str(user.id)})
        elif user.groups.filter(name="User").exists():
            login(request, user)
            return JsonResponse({'status':'user','lid':str(user.id)})
        else:
            return JsonResponse({'status':'fail'})
    return JsonResponse({'status': 'fail'})


def UserRegistrationFlutter(request):
    name=request.POST['name']
    place=request.POST['place']
    phone=request.POST['phone']
    email=request.POST['email']
    age=request.POST['age']
    gender=request.POST['gender']
    blood_group=request.POST['blood_group']
    username=request.POST['username']
    password=request.POST['password']
    user=User.objects.create(username=username,password=make_password(password))
    user.save()
    user.groups.add(Group.objects.get(name='User'))
    ob=user_table()
    ob.name=name
    ob.place=place
    ob.phone=phone
    ob.email=email
    ob.age=age
    ob.gender=gender
    ob.blood_group=blood_group
    ob.LOGIN=user
    ob.save()
    return JsonResponse({'status':'ok'})




def user_send_blood_request(request):
    lid=request.POST['lid']
    blood_group=request.POST['blood_group']
    blood_unit=request.POST['blood_unit']
    details=request.POST['details']

    var=blood_request_table()
    var.LOGIN=User.objects.get(id=lid)
    var.blood_group=blood_group
    var.blood_unit=blood_unit
    var.details=details
    var.date=datetime.now().today().date()
    var.status='pending'
    var.save()
    return JsonResponse({'status':'ok'})


def user_view_blood_request(request):
    lid=request.POST['lid']
    l=[]
    var=blood_request_table.objects.filter(LOGIN_id=lid).order_by('id')
    for i in var:
        l.append({
            'id':i.id,
            'blood_group':str(i.blood_group),
            'blood_unit':str(i.blood_unit),
            'details':str(i.details),
            'date':str(i.date),
            'status':str(i.status),
        })

    return JsonResponse({'status':'ok','data':l})







def user_viewhospital(request):
    l=[]
    ab=hospital_table.objects.all()
    for i in ab:
        l.append({
            'id':i.id,
            'name':i.name,
            'place':i.place,
            'post':i.post,
            'phone':i.phone,
            'email':i.email,
            'latitude':i.latitude,
            'longititude':i.longititude,
        })
    return JsonResponse({'status':'ok','data':l})

def user_viewblood_bank(request):
    hid=request.POST['hid']
    l=[]
    ab=blood_bank_table.objects.filter(hospital_id=hid)
    for i in ab:
        l.append({
            'id':i.id,
            'name':i.name,
            'place':i.place,
            'email':i.email,
            'latitude':i.latitude,
            'longititude':i.longititude,
        })
    return JsonResponse({'status': 'ok', 'data': l})




def sendcomplaint(request):
    user_id=request.POST['lid']
    complaints=request.POST['complaint']

    obj=complaint_table()
    obj.USER=user_table.objects.get(LOGIN_id=user_id)
    obj.complaint=complaints
    obj.date=datetime.today()
    obj.reply="pending"

    obj.save()

    return JsonResponse({'status':'ok'})


def viewcomplaint(request):
    user_id=request.POST['lid']
    l=[]
    ab=complaint_table.objects.filter(USER__LOGIN_id=user_id)
    for i in ab:
        l.append({
            'id':str(id),
            'complaint':str(i.complaint),
            'replay':str(i.reply),
            'USER':str(i.USER),
            'date':str(i.date),

        })

    return JsonResponse({'status':'ok','data':l})



def send_feedback(request):
    lid=request.POST['lid']
    feedback=request.POST['feedback']
    rating=request.POST['rating']


    ob=feedback_table()
    ob.USER=user_table.objects.get(LOGIN_id=lid)
    ob.feedback=feedback
    ob.rating=rating
    ob.date=datetime.now().today()
    ob.save()
    return JsonResponse({'status': 'ok'})


def Viewfeedback(request):
    user_id=request.POST['lid']
    l=[]
    ab=feedback_table.objects.filter(USER__LOGIN_id=user_id)
    for i in ab:
        l.append({
            'id':str(id),
            'USER':str(i.USER.name),
            'feedback':str(i.feedback),
            'rating':str(i.rating),
            'date':str(i.date),

        })
    return JsonResponse({'status':'ok','data':l})





def user_view_profile(request):
    lid = request.POST['lid']
    user = user_table.objects.get(LOGIN=lid)


    return JsonResponse({
        'status': "ok",
        'name': str(user.name),
        'place': str(user.place),
        'email': str(user.email),
        'age': str(user.age),
        'gender': str(user.gender),
        'blood_group': str(user.blood_group),
        'phone': str(user.phone),
    })





def user_update_profile(request):
    name = request.POST['name']
    place = request.POST['place']
    phone = request.POST['phone']
    email = request.POST['email']
    age = request.POST['age']
    gender = request.POST['gender']
    blood_group = request.POST['blood_group']
    lid = request.POST['lid']
    ob=user_table.objects.get(LOGIN=lid)
    if 'photo' in request.FILES:
        photo=request.FILES['photo']
        ob.photo=photo
        ob.save()
    ob.name=name
    ob.place=place
    ob.email=email
    ob.age=age
    ob.gender=gender
    ob.blood_group=blood_group
    ob.phone=phone
    ob.save()
    return JsonResponse({'status':'ok'})




from django.http import JsonResponse
from .models import blood_request_table, User  # adjust import as needed

# def view_others_blood_request(request):
#     lid = request.POST.get('lid')
#     response_data = []
#
#     if lid is None:
#         return JsonResponse({'status': 'error', 'message': 'Missing lid'})
#
#     requests = blood_request_table.objects.exclude(LOGIN_id=lid).order_by('id')
#
#     for req in requests:
#         response_data.append({
#             'id': req.id,
#             'blood_group': str(req.blood_group),
#             'details': str(req.details),
#             'status': str(req.status),
#             'date': str(req.date),
#             'name': str(req.LOGIN.first_name),
#         })
#
#     return JsonResponse({'status': 'ok', 'data': response_data})



#
# def view_others_blood_request(request):
#
#     lid = request.POST.get('lid')
#     print("JJJJJJJJJJJJJJJJJJJ",lid)
#     response_data = []
#
#     if lid is None:
#         return JsonResponse({'status': 'error', 'message': 'Missing lid'})
#
#     try:
#         user = user_table.objects.get(LOGIN_id=lid)
#
#         user_blood_group = user.blood_group
#     except user_table.DoesNotExist:
#         return JsonResponse({'status': 'error', 'message': 'User not found'})
#
#     requests = blood_request_table.objects.exclude(LOGIN_id=lid).filter(
#         blood_group=user_blood_group,status="pending"
#     ).order_by('id')
#
#     for req in requests:
#         response_data.append({
#             'id': req.id,
#             'blood_group': str(req.blood_group),
#             'blood_unit': str(req.blood_unit),
#             'details': str(req.details),
#             'status': str(req.status),
#             'date': str(req.date),
#             # 'name': str(req.LOGIN.first_name),
#         })
#
#     return JsonResponse({'status': 'ok', 'data': response_data})






def view_others_blood_request(request):
    lid = request.POST.get('lid')

    if not lid:
        return JsonResponse({'status': 'error', 'message': 'Missing lid'})

    try:
        current_user = user_table.objects.get(LOGIN_id=lid)
    except user_table.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'User not found'})

    requests = blood_request_table.objects.filter(
        status="pending",
        blood_group=current_user.blood_group,
        LOGIN__user_table__isnull=False
    ).exclude(
        LOGIN=current_user.LOGIN
    ).order_by('-id')

    response_data = []
    for req in requests:
        response_data.append({
            'id': req.id,
            'blood_group': req.blood_group,
            'blood_unit': req.blood_unit,
            'details': req.details,
            'status': req.status,
            'date': str(req.date),
            'name': req.LOGIN.username,
        })

    return JsonResponse({'status': 'ok', 'data': response_data})






def user_donate_blood(request):
    rid=request.POST['rid']
    lid=request.POST['lid']
    var=blood_request_table.objects.filter(id=rid).update(status='Donate')
    return JsonResponse({'status': 'ok'})






def view_top_donors(request):
     lid = request.POST.get('lid')

     user = user_table.objects.get(LOGIN_id=lid)
     user_blood_group = user.blood_group

     donations = blood_request_table.objects.filter(
         status='Donate',
         blood_group=user_blood_group
     )

     donor_login_ids = set()
     for donation in donations:
         donor_login_ids.add(donation.LOGIN.id)

     result = []
     for login_id in donor_login_ids:
         donor_user = user_table.objects.filter(LOGIN_id=login_id).first()
         if donor_user:
            result.append({
                 'name': donor_user.name,
                 'place': donor_user.place,
                 'phone': donor_user.phone,
              'email': donor_user.email,
             'age': donor_user.age,
                 'gender': donor_user.gender,
                 'blood_group': donor_user.blood_group
             })
     print(result,'user======')
     return JsonResponse({'status': 'success', 'donors': result})







# def user_donatedonate_blood(request):
#     lid = request.POST.get('lid')
#     request_id = request.POST.get('request')
#
#     if not blood_response_table.objects.filter(
#         LOGIN_id=lid, REQUEST_id=request_id
#     ).exists():
#         blood_response_table.objects.create(
#             date=datetime.now().date(),
#             LOGIN_id=lid,
#             REQUEST_id=request_id
#         )
#
#     return JsonResponse({"status": "ok"})




from datetime import datetime
from django.http import JsonResponse

def user_donatedonate_blood(request):
    lid = request.POST.get('lid')
    request_id = request.POST.get('request')

    if not blood_response_table.objects.filter(
        LOGIN_id=lid,
        REQUEST_id=request_id
    ).exists():
        blood_response_table.objects.create(
            date=datetime.now().date(),
            LOGIN_id=lid,
            REQUEST_id=request_id,
            # status='pending'
        )

    return JsonResponse({"status": "ok"})




def view_blood_responses(request):
    lid = request.POST.get('lid')

    responses = blood_response_table.objects.filter(LOGIN_id=lid)

    data = []
    for r in responses:
        data.append({
            'blood_group': r.REQUEST.blood_group,
            'blood_unit': r.REQUEST.blood_unit,
            'request_date': str(r.REQUEST.date),
            'donation_date': str(r.date),
        })

    return JsonResponse({'status': 'ok', 'data': data})




# def view_blood_responses(request):
#     lid=request.POST['lid']
#     responses = blood_response_table.objects.filter(LOGIN_id=lid)
#
#     data = []
#     for r in responses:
#         data.append({
#             'blood_group': r.REQUEST.blood_group,
#             'LOGIN': r.LOGIN.uername,
#             'donation_date': r.date,
#         })
#
#     return JsonResponse({'status': 'ok', 'data': data})


#########################pateint##########################################


def patient_viewhospital(request):
    l=[]
    ab=hospital_table.objects.all()
    for i in ab:
        l.append({
            'id':i.id,
            'name':i.name,
            'place':i.place,
            'post':i.post,
            'phone':i.phone,
            'email':i.email,
            'latitude':i.latitude,
            'longititude':i.longititude,
        })
    return JsonResponse({'status':'ok','data':l})


def patient_viewdoner(request):
    did=request.POST['donerid']
    l=[]
    ab=organ_doner_details_table.objects.filter(HOSPITAL_id=did)
    for i in ab:
        l.append({
            'id':i.id,
            'name':i.name,
            'age':i.age,
            'gender':i.gender,
            'blood_group':i.blood_group,
            'phone':i.phone,
            'email':i.email,
            'organ_type':i.organ_type,
        })
    return JsonResponse({'status':'ok','data':l})











#
# from django.http import JsonResponse
# from collections import defaultdict
# from .models import blood_request_table, user_table
#
# def view_top_donors(request):
#     lid = request.POST.get('lid')
#
#       # current_user = user_table.objects.get(LOGIN_id=lid)
#       # user_blood_group = current_user.blood_group
#
#     requests=blood_request_table.objects.all()
#     for i in requests:
#
#
#      return JsonResponse({'status': 'success',})
#
#
#
#
def patient_view_assigned_donor(request):
    lid = request.POST['lid']
    l = []
    data = orgen_request_table.objects.filter(PATIENT__LOGIN_id=lid)
    for i in data:
        l.append({
            'id': i.id,
            'donar': str(i.donar.name),
            'hospital': str(i.hospital.name),
            # 'PATIENT': str(i.PATIENT.name),
            'request': str(i.requestt),  # <-- Changed here from i.request to i.requestt
            'date': str(i.date),
        })
    return JsonResponse({'status': 'ok', 'data': l})


#
#
#
# # def view_frequent_doner_fn(request):
# #     lid=request.POST['lid']
# #     bg=request.POST['bg']
# #     l=[]
# #     ob=user_table.objects.exclude(LOGIN__id=lid).filter(blood_group=bg)
# #     res=[]
# #     for i in ob:
# #         obb=do
# #     return JsonResponse({'status': 'ok','data':l,})
#




def switching(request):
    lid=request.POST['lid']
    name=request.POST['name']
    age=request.POST['age']
    gender=request.POST['gender']
    blood_group=request.POST['blood_group']
    organ=request.POST['organ']
    phone=request.POST['phone']
    details=request.POST['details']

    ab=patienttopatient_table()
    ab.patient=patient_table.objects.get(LOGIN_id=lid)
    ab.name=name
    ab.age=age
    ab.gender=gender
    ab.blood_group=blood_group
    ab.organ=organ
    ab.phone=phone
    ab.details=details
    ab.save()
    return JsonResponse({"status":"ok"})


#
# def view_request_switching(request):
#     l=[]
#     ob=patienttopatient_table.objects.all()
#     for i in ob:
#         l.append({
#             'id':i.id,
#             'name':i.name,
#             'age':i.age,
#             'gender':i.gender,
#             'blood_group':i.group,
#         })
#     return JsonResponse({'status': 'ok','data':l,})

# def my_patient_to_patient(request):
#     lid=request.POST['lid']
#     data = []
#
#     my_patient = patient_table.objects.get(LOGIN_id=lid)
#
#     excluded_patients = patienttopatient_table.objects.exclude(
#         patient__LOGIN_id=lid
#     )
#
#     included_patients = patienttopatient_table.objects.filter(
#         patient__LOGIN_id=lid
#     )
#
#     # Other users → request allowed
#     for i in excluded_patients:
#         req=patienttopatient_request_table.objects.filter(patienttopatient=i,patient=my_patient)
#         data.append({
#             'id': str(i.id),
#             'name': i.name,
#             'age': i.age,
#             'gender': i.gender,
#             'blood_group': i.blood_group,
#             'organ': i.organ,
#             'phone': i.phone,
#             'details': i.details,
#             'can_edit': False,   # means NOT mine → show request
#         })
#
#     # My own data → no request
#     for i in included_patients:
#         data.append({
#             'id': str(i.id),
#             'name': i.name,
#             'age': i.age,
#             'gender': i.gender,
#             'blood_group': i.blood_group,
#             'organ': i.organ,
#             'phone': i.phone,
#             'details': i.details,
#             'can_edit': True,    # means mine → hide request
#         })
#
#     return JsonResponse({"status":"ok","data":data}
#     )


from django.http import JsonResponse

def my_patient_to_patient(request):
    lid = request.POST.get('lid')

    if not lid:
        return JsonResponse({"status": "error", "message": "Login required"})

    data = []

    my_patient = patient_table.objects.get(LOGIN_id=lid)

    # Vere patients add cheytha data
    excluded_patients = patienttopatient_table.objects.exclude(
        patient__LOGIN_id=lid
    )

    # Ningal thanne add cheytha data
    included_patients = patienttopatient_table.objects.filter(
        patient__LOGIN_id=lid
    )

    # 🔹 Other patients → request possible
    for i in excluded_patients:
        already_requested = patienttopatient_request_table.objects.filter(
            patienttopatient=i,
            patient=my_patient
        ).exists()

        data.append({
            'id': str(i.id),
            'name': i.name,
            'age': i.age,
            'gender': i.gender,
            'blood_group': i.blood_group,
            'organ': i.organ,
            'phone': i.phone,
            'details': i.details,
            'can_edit': False,          # not my data
            'requested': already_requested,  # NEW
        })

    # 🔹 My own data → no request
    for i in included_patients:
        data.append({
            'id': str(i.id),
            'name': i.name,
            'age': i.age,
            'gender': i.gender,
            'blood_group': i.blood_group,
            'organ': i.organ,
            'phone': i.phone,
            'details': i.details,
            'can_edit': True,    # my data
            'requested': False,
        })

    return JsonResponse({"status": "ok", "data": data})



def patientrequest(request):
    lid=request.POST['lid']
    pid=request.POST['pid']
    req=request.POST['req']

    ob=patienttopatient_request_table()
    ob.patient=patient_table.objects.get(LOGIN_id=lid)
    ob.patienttopatient=patienttopatient_table.objects.get(id=pid)
    ob.req=req
    ob.status="pending"
    ob.date=datetime.now().today()
    ob.save()
    return JsonResponse({"status":"ok"})


#
# def patientviewrequest(request):
#     lid = request.POST['lid']
#     pid=request.POST['pid']
#     l = []
#     ab = patienttopatient_request_table.objects.filter(patient__LOGIN_id=lid)
#     for i in ab:
#         l.append({
#             'id': i.id,
#             'patient': i.patient.name,
#             'req': i.req,
#             'status': i.status,
#             'date': i.date,
#         })
#     return JsonResponse({'status': 'ok', 'data': l})



from django.http import JsonResponse
from .models import patienttopatient_request_table

from django.http import JsonResponse
from .models import patienttopatient_table, patienttopatient_request_table


#
# #
# def patientviewrequest(request):
#     lid = request.POST.get('lid')
#     if not lid:
#         return JsonResponse({'status': 'error', 'message': 'Missing lid'})
#
#     # Fetch requests made by this patient
#     requests = patienttopatient_request_table.objects.filter(patient__LOGIN_id=lid)
#
#     data = []
#     for r in requests:
#         ptp = r.patienttopatient  # related patient
#         data.append({
#             'id': r.id,  # use 'id' to match Flutter code
#             'req': r.req,
#             'status': r.status,
#             'date': str(r.date),
#             'patient_id': ptp.id,
#             'name': ptp.name,
#             'age': ptp.age,
#             'gender': ptp.gender,
#             'blood_group': ptp.blood_group,
#             'organ': ptp.organ,
#             'phone': ptp.phone,
#             'details': ptp.details,
#         })
#
#     return JsonResponse({'status': 'ok', 'data': data})
# #
# def acceptrequest(request, id):
#     try:
#         r = patienttopatient_request_table.objects.get(id=id)
#         r.status = "accepted"
#         r.save()
#         return JsonResponse({"status": "ok"})
#     except patienttopatient_request_table.DoesNotExist:
#         return JsonResponse({"status": "error", "message": "Request not found"})
#
#
#
#
# def rejectrequest(request, id):
#     try:
#         r = patienttopatient_request_table.objects.get(id=id)
#         r.status = "pending"
#         r.save()
#         return JsonResponse({"status": "ok"})
#     except patienttopatient_request_table.DoesNotExist:
#         return JsonResponse({"status": "error", "message": "Request not found"})



from django.http import JsonResponse
from .models import patienttopatient_request_table


def acceptrequest(request, id):
    try:
        r = patienttopatient_request_table.objects.get(id=id)
        if r.req != "patient":  # Only allow patient requests
            return JsonResponse({"status": "error", "message": "Cannot accept non-patient requests"})

        r.status = "accepted"
        r.save()
        return JsonResponse({"status": "ok"})
    except patienttopatient_request_table.DoesNotExist:
        return JsonResponse({"status": "error", "message": "Request not found"})

#
# def rejectrequest(request, id):
#     try:
#         r = patienttopatient_request_table.objects.get(id=id)
#         if r.req != "patient":  # Only allow patient requests
#             return JsonResponse({"status": "error", "message": "Cannot reject non-patient requests"})
#
#         r.status = "pending"
#         r.save()
#         return JsonResponse({"status": "ok"})
#     except patienttopatient_request_table.DoesNotExist:
#         return JsonResponse({"status": "error", "message": "Request not found"})
#


from django.http import JsonResponse
from .models import patient_table, patienttopatient_request_table

def patient_all_requests(request):
    lid = request.POST.get('lid')

    if not lid:
        return JsonResponse({'status': 'error', 'message': 'Login id missing'})

    patient = patient_table.objects.get(LOGIN_id=lid)

    # 🔹 1. Sent requests (njan ayacha)
    sent_requests = patienttopatient_request_table.objects.filter(
        patient=patient
    )

    sent_data = []
    for r in sent_requests:
        receiver = r.patienttopatient.patient
        sent_data.append({
            'request_id': r.id,
            'to_name': receiver.name,
            'to_phone': receiver.phone,
            'organ': r.patienttopatient.organ,
            'status': r.status,
            'date': r.date,
            'type': 'sent'
        })

    # 🔹 2. Incoming requests (enikk vanna)
    incoming_requests = patienttopatient_request_table.objects.filter(
        patienttopatient__patient=patient
    )

    incoming_data = []
    for r in incoming_requests:
        sender = r.patient
        incoming_data.append({
            'request_id': r.id,
            'from_name': sender.name,
            'from_phone': sender.phone,
            'blood_group': sender.blood_group,
            'organ': r.patienttopatient.organ,
            'status': r.status,
            'date': r.date,
            'type': 'incoming'
        })

    return JsonResponse({
        'status': 'success',
        'sent_requests': sent_data,
        'incoming_requests': incoming_data
    })



def update_patient_request_status(request):
    rid = request.POST.get('rid')
    status = request.POST.get('status')
    lid = request.POST.get('lid')

    print("RID:", rid)
    print("STATUS:", status)
    print("LID:", lid)

    if not rid or not status or not lid:
        return JsonResponse({'status': 'error', 'message': 'Missing parameters'})

    try:
        patient = patient_table.objects.get(LOGIN_id=lid)

        req = patienttopatient_request_table.objects.get(
            id=rid,
            patienttopatient__patient=patient
        )

        if req.status != 'pending':
            return JsonResponse({
                'status': 'error',
                'message': 'Already processed'
            })

        req.status = status
        req.save()

        return JsonResponse({
            'status': 'success',
            'message': 'Updated successfully'
        })

    except patienttopatient_request_table.DoesNotExist:
        return JsonResponse({
            'status': 'error',
            'message': 'Unauthorized or not found'
        })






from django.http import JsonResponse
from django.db.models import Count, Min, Max


def patient_dashboard_counts(request):
    lid = request.POST.get('lid')

    if not lid:
        return JsonResponse({'status': 'error', 'message': 'Login required'})

    patient = patient_table.objects.get(LOGIN_id=lid)

    total_hospitals = hospital_table.objects.count()

    total_donors = organ_doner_details_table.objects.count()

    total_requests = patienttopatient_request_table.objects.filter(
        patient=patient
    ).count()

    completed_requests = patienttopatient_request_table.objects.filter(
        patient=patient,
        status='completed'
    ).count()

    pending_requests = patienttopatient_request_table.objects.filter(
        patient=patient,
        status='pending'
    ).count()

    incoming_requests = patienttopatient_request_table.objects.filter(
        patienttopatient__patient=patient
    ).count()

    return JsonResponse({
        'status': 'ok',
        'counts': {
            'total_hospitals': total_hospitals,
            'total_donors': total_donors,
            'total_requests': total_requests,
            'completed_requests': completed_requests,
            'pending_requests': pending_requests,
            'incoming_requests': incoming_requests,
        }
    })



#
# def patient_view_donor_requests(request):
#     lid = request.POST['lid']
#
#     l = []
#
#     qs = orgen_request_table.objects.filter(PATIENT__LOGIN_id=lid)
#
#     for i in qs:
#         l.append({
#             'id': i.id,
#             'donor_name': i.name,
#             'donor_age': i.age,
#             'donor_place': i.place,
#             'donor_phone': i.phone,
#             'blood_group': i.blood_group,
#             'organ_type': i.organ_type,
#             'status': i.status,
#             'date': i.date,
#         })
#
#     return JsonResponse({'status': 'ok', 'data': l})
#


