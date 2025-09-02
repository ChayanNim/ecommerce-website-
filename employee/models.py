from django.db import models

# Create your models here.
class Employe(models.Model): # Employe नाम का एक model class बना रहे हैं जो models.Model से inherit करता है। इसका मतलब है कि यह Django का एक model है।
    eid=models.IntegerField(primary_key=True) # इसका मतलब है कि आप एक नया database table बना रहे हो जिसका नाम Employe model से represent होगा। यह table में एक column बनेगा eid नाम से। हर employee का अलग eid)।
    name=models.CharField(max_length=50) # CharField का मतलब है ये string (text) field है।
    age=models.IntegerField() #Employee की age number (integer) में store होगी।
    mobile=models.CharField(max_length=15,unique=True) # CharField use किया क्योंकि mobile number में +91, -, space जैसी चीज़ें भी हो सकती हैं।
    email=models.EmailField(max_length=25,unique=True) # EmailField use किया ताकि email का format सही हो।
    city=models.CharField(max_length=50) # CharField use किया क्योंकि city का नाम text होता है।
    salary=models.FloatField() # FloatField use किया ताकि decimal values भी store हो सके।
class Meta: # Meta class का use करके हम model के बारे में extra information दे सकते हैं।
    db_table="empdata" # db_table attribute से हम database में जो table बनेगा उसका नाम define कर सकते हैं। यहां हमने "empdata" रखा है।