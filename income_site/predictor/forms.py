from django import forms

class IncomeForm(forms.Form):
    age = forms.IntegerField(min_value=17, max_value=90)
    workclass = forms.CharField(max_length=50)
    fnlwgt = forms.IntegerField(min_value=1)
    education = forms.CharField(max_length=50)
    educational_num = forms.IntegerField(label="educational-num", min_value=1)
    marital_status = forms.CharField(label="marital-status", max_length=50)
    occupation = forms.CharField(max_length=50)
    relationship = forms.CharField(max_length=50)
    race = forms.CharField(max_length=50)
    gender = forms.CharField(max_length=20)
    capital_gain = forms.IntegerField(label="capital-gain", min_value=0)
    capital_loss = forms.IntegerField(label="capital-loss", min_value=0)
    hours_per_week = forms.IntegerField(label="hours-per-week", min_value=1, max_value=99)
    native_country = forms.CharField(label="native-country", max_length=50)
