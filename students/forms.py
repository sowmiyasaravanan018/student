from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name','email','course','age']

        
        widgets ={
            'name': forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Enter full name'
                }
             ),
          

            'email': forms.EmailInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Enter email'
                }
             ),


             'course': forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Enter course'
                }
            ),    


             'age': forms.NumberInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Enter age',
                    'min':'10'
                }
             ),       
        }