import sys #importing sys module to check python version and float info
print(sys.version )
from decimal import Decimal
from fractions import Fraction
ideal_temp=95.5
current_temp=97.88999999

print(f"Is the tea ready to serve? {ideal_temp}")
print(f"current temperature of tea: {current_temp}")
print(f"Difference in temperature: {current_temp-ideal_temp} degree celsius")

print(sys.float_info )