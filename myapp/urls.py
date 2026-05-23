

from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('adminhome/',views.adminhome),
    path('logins/',views.logins),
    path('login_post/',views.login_post),
    # path('add_orgen/',views.add_orgen),
    # path('manage_orgen/',views.manage_orgen),
    path('send_reply/<id>',views.send_reply),
    path('send_reply_post/',views.send_reply_post),
    path('verify_hospital/',views.verify_hospital),
    path('accept_hospital/<id>',views.accept_hospital),
    path('reject_hospital/<id>',views.reject_hospital),
    # path('addorgenpost',views.addorgenpost)/,
    path('deleteorfen/<id>',views.deleteorfen),
    path('view_complaint/',views.view_complaint),
    path('view_feedback/',views.view_feedback),

    path('hospitalhome/',views.hospitalhome),
    path('hospital_view_stock/',views.hospital_view_stock),
    path('Add_patient/',views.Add_patient),
    path('edit_patient/<id>/',views.edit_patient),
    # path('Organ_donar_details/', views.Organ_donar_details),
    path('Blood/',views.Blood),
    path('edit_bloodbank/<id>/',views.edit_bloodbank),
    path('Details/',views.Details),
    path('Manage_patients_detials/', views.Manage_patients_detials),
    path('Register/',views.Register),
    path('sendrequestorgan_get/<id>/',views.sendrequestorgan_get),
    path('View_blood_bank/',views.View_blood_bank),
    path('View_blood_request/', views.View_blood_request),
    # path('View_matching_organ_details/',views. View_matching_organ_details),
    path('View_organ_request/', views.View_organ_request),
    path('View_other_organ_request/', views.View_other_organ_request),
    path('vieworgenrequest/', views.vieworgenrequest),
    path('sendrequestorgen/', views.sendrequestorgen),
    path('Register_POST', views.Register_POST),
    path('add_orgen_details/', views.add_orgen_details),
    path('Add_patient_post/',views.Add_patient_post),
    path('Blood_POST/',views.Blood_POST),
    # path('add_orgen_details_POST/',views.add_orgen_details_POST),
    path('my_organ_donors/',views.my_organ_donors),
    path('add_organ_donor_post/',views.add_organ_donor_post),
    path('edit_donor_post/',views.edit_donor_post),
    # path('patient_view_donor_requests/',views.patient_view_donor_requests),
    # path('accept_reject_organ_request/',views.accept_reject_organ_request),
    path('edit_patient_post/',views.edit_patient_post),
    path('delete_donor_details/<id>/',views.delete_donor_details),
    path('edit_donor/<id>/',views.edit_donor),
    path('delete_patient/<id>/',views.delete_patient),
    path('matchingorgandonor/<group>/<type>/',views.matchingorgandonor),
    path('hs_view_other_hs_matchin_orgon/<blood_group>/<organ_type>/<age>/',views.hs_view_other_hs_matchin_orgon),
    path('sent_request/<id>/',views.sent_request),
    path('AcceptRequest/<id>/',views.AcceptRequest),
    path('RejectRequest/<id>/',views.RejectRequest),
    path('deletebloodbank/<id>/',views.deletebloodbank),
    path('blood_request_view/',views.blood_request_view),
    path('blood_request/',views.blood_request),
    path('Edit_Blood_POST/',views.Edit_Blood_POST),


    path('blood_bank_home/',views.blood_bank_home),
    path('viewBloodRequest/',views.viewBloodRequest),
    path('AcceptBloodRequest/<id>/',views.AcceptBloodRequest),
    path('RejectBloodRequest/<id>/',views.RejectBloodRequest),
    path('ViewResponse/',views.ViewResponse),
    path('LogOut/',views.LogOut),



    ########flutter########

    path('LoginPostFlutter/',views.LoginPostFlutter),
    path('UserRegistrationFlutter/',views.UserRegistrationFlutter),
    path('user_send_blood_request/',views.user_send_blood_request),
    path('user_viewhospital/',views.user_viewhospital),
    path('user_view_blood_request/', views.user_view_blood_request),
    path('view_others_blood_request/', views.view_others_blood_request),
    path('user_donate_blood/', views.user_donate_blood),
    path('user_viewblood_bank/', views.user_viewblood_bank),
    path('sendcomplaint/', views.sendcomplaint),
    path('viewcomplaint/', views.viewcomplaint),
    path('Viewfeedback/', views.Viewfeedback),
    path('send_feedback/', views.send_feedback),
    path('user_view_profile/', views.user_view_profile),
    path('user_update_profile/', views.user_update_profile),
    path('patient_viewhospital/', views.patient_viewhospital),
    path('patient_viewdoner/', views.patient_viewdoner),
    path('switching/', views.switching),
    path('my_patient_to_patient/', views.my_patient_to_patient),
    path('stock_update/', views.stock_update),
    path('stock_update_post/', views.stock_update_post),
    path('view_stock_update/', views.view_stock_update),
    path('patientrequest/', views.patientrequest),
    path('update_blood/<id>', views.update_blood),
    path('update_blood_post/', views.update_blood_post),
    # path('patientviewrequest/', views.patientviewrequest),
    path('patient_all_requests/',views.patient_all_requests),
    path('update_patient_request_status/',views.update_patient_request_status),
    path('user_donatedonate_blood/',views.user_donatedonate_blood),
    path('view_blood_responses/',views.view_blood_responses),
    path('viewBloodRequestsAndFrequentDonors/',views.viewBloodRequestsAndFrequentDonors),


    # path('incoming_patient_requests/', views.incoming_patient_requests),
    path('acceptrequest/<id>/', views.acceptrequest),
    # path('rejectrequest/<id>/', views.rejectrequest),



   # /patient
    path('patient_view_assigned_donor/', views.patient_view_assigned_donor),

]


