from django.urls import include, path
from . import views
from rest_framework.routers import DefaultRouter


router =  DefaultRouter()   
router.register('employees', views.EmployeeViewSet, basename='employee')

urlpatterns = [
    path('students/', views.studentsView),
    path('students/<int:pk>/', views.studentDetailView),

    # Class Based Views we use .as_view() method to convert the class-based view into a view function that can be used in the URL patterns.
    # path('employees/', views.Employees.as_view()),
    # path('employees/<int:pk>/', views.EmployeeDetail.as_view()),


    # we'll have to use routers for viewsets because they automatically generate the URL patterns for the viewset based on the actions defined in the viewset (e.g., list, create, retrieve, update, destroy). This can save us a lot of time and effort in defining the URL patterns manually for each action.
    path('', include(router.urls)),

    path('blogs/', views.BlogsView.as_view()),
    path('comments/', views.CommentsView.as_view()),

    path('blogs/<int:pk>/', views.BlogDetailView.as_view()),
    path('comments/<int:pk>/', views.CommentDetailView.as_view()),
]