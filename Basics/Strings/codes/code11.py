# write a program to parse a email id to print from which emsil server it was sent and when
info="From anishsenapti@gamil.com sun october 12 20:29:35 2025"
start=info.find("@")+1
end=info.find(".com")+4
mailserver=info[start:end]
start=end+1
end=len(info)
date_time=info[start:end]
print("The email has been sent through ",mailserver)
print("It was sent on ",date_time)
