import datetime as dt
năm = int(input('Nhập năm sinh: '))
tuổi = dt.datetime.now().year - năm
print('Tuổi của bạn là:', tuổi)