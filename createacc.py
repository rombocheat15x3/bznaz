import hmac
import hashlib
import requests
import string
import random
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import json
from protobuf_decoder.protobuf_decoder import Parser
import codecs
import time
import base64
import os
from datetime import datetime
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

hEx_KeY = "32656534343831396539623435393838343531343130363762323831363231383734643064356437616639643866376530306331653534373135623764316533"
MaIn_KeY = bytes.fromhex(hEx_KeY)

ReGiOnMaP = {
    "ME": "ar", "IND": "hi", "ID": "id", "VN": "vi", "TH": "th",
    "BD": "bn", "PK": "ur", "TW": "zh", "EU": "en", "CIS": "ru",
    "NA": "en", "SAC": "es", "BR": "pt"
}

ReGiOnUrLs = {
    "IND": "https://client.ind.freefiremobile.com/",
    "ID": "https://clientbp.ggpolarbear.com/",
    "BR": "https://client.us.freefiremobile.com/",
    "ME": "https://clientbp.common.ggbluefox.com/",
    "VN": "https://clientbp.ggpolarbear.com/",
    "TH": "https://clientbp.common.ggbluefox.com/",
    "CIS": "https://clientbp.ggpolarbear.com/",
    "BD": "https://clientbp.ggpolarbear.com/",
    "PK": "https://clientbp.ggpolarbear.com/",
    "SG": "https://clientbp.ggpolarbear.com/",
    "NA": "https://client.us.freefiremobile.com/",
    "SAC": "https://client.us.freefiremobile.com/",
    "EU": "https://clientbp.ggpolarbear.com/",
    "TW": "https://clientbp.ggpolarbear.com/",
}

GlObAl_OB = "OB52"
GlObAl_VeRsIoN = "1.120.1"
GlObAl_UrL = "https://clientbp.ggpolarbear.com/"

def cLeAr():
    os.system("cls" if os.name == "nt" else "clear")

def AuToUpDaTE():
    global GlObAl_OB, GlObAl_VeRsIoN, GlObAl_UrL
    try:
        from google_play_scraper import app as gApP
        rEsUlT = gApP("com.dts.freefireth", lang="fr", country="fr")
        vErSiOn = rEsUlT["version"]
        r = requests.get(
            f"https://bdversion.ggbluefox.com/live/ver.php"
            f"?version={vErSiOn}&lang=ar&device=android&channel=android"
            f"&appstore=googleplay&region=ME&whitelist_version=1.3.0"
            f"&whitelist_sp_version=1.0.0&device_name=google%20G011A"
            f"&device_CPU=ARMv7%20VFPv3%20NEON%20VMH&device_GPU=Adreno%20(TM)%20640&device_mem=1993",
            timeout=12, verify=False
        ).json()
        uRl = r.get("server_url", GlObAl_UrL)
        oB = r.get("latest_release_version", GlObAl_OB)
        try:
            oBnUm = f"OB{int(oB.split('.')[1]) - 66}"
        except Exception:
            oBnUm = "OB52"
        GlObAl_OB = oBnUm
        GlObAl_VeRsIoN = vErSiOn
        GlObAl_UrL = uRl
        return uRl, oBnUm, vErSiOn
    except Exception:
        return GlObAl_UrL, GlObAl_OB, GlObAl_VeRsIoN

def HeAdEr():
    bAnNeR = """
     ██████╗░░█████╗░███╗░░░███╗██████╗░░█████╗░
     ██╔══██╗██╔══██╗████╗░████║██╔══██╗██╔══██╗
     ██████╔╝██║░░██║██╔████╔██║██████╦╝██║░░██║
     ██╔══██╗██║░░██║██║╚██╔╝██║██╔══██╗██║░░██║
     ██║░░██║╚█████╔╝██║░╚═╝░██║██████╦╝╚█████╔╝
     ╚═╝░░╚═╝░╚════╝░╚═╝░░░░░╚═╝╚═════╝░░╚════╝░▀ ░
     ▒▓▒░ ░  ░░░ ▒░ ░░▒▓▒ ▒ ▒ ░ ▒▓ ░▒▓░░ ░▒ ▒  ░
   ░▒ ░      ░ ░  ░░░▒░ ░ ░   ░▒ ░ ▒░  ░  ▒   
        ░░          ░     ░░░ ░ ░   ░░   ░ ░        
            ░  ░    ░        ░     ░ ░
        RoMboo IS HERE
    """
    print(bAnNeR)
    print("Fetching version...")
    uRl, oB, vEr = AuToUpDaTE()
    print(f"OB VERSION  -> {oB}")
    print(f"APP VERSION -> {vEr}")
    print(f"SERVER URL  -> {uRl}")
    print("")

def GeTlAnG(cOdE):
    return ReGiOnMaP.get(cOdE, "en")

def GeTuRl(cOdE):
    return ReGiOnUrLs.get(cOdE, "https://clientbp.ggpolarbear.com/")

def eNcVr(nUm):
    if nUm < 0:
        return b""
    rEsUlT = []
    while True:
        bYtE = nUm & 0x7F
        nUm >>= 7
        if nUm:
            bYtE |= 0x80
        rEsUlT.append(bYtE)
        if not nUm:
            break
    return bytes(rEsUlT)

def cReAtEvAr(fN, vAl):
    return eNcVr((fN << 3) | 0) + eNcVr(vAl)

def cReAtElEnGtH(fN, vAl):
    eNc = vAl.encode() if isinstance(vAl, str) else vAl
    return eNcVr((fN << 3) | 2) + eNcVr(len(eNc)) + eNc

def cReAtEpRoTo(fIeLdS):
    pAcKeT = bytearray()
    for fN, vAl in fIeLdS.items():
        if isinstance(vAl, dict):
            pAcKeT.extend(cReAtElEnGtH(fN, cReAtEpRoTo(vAl)))
        elif isinstance(vAl, int):
            pAcKeT.extend(cReAtEvAr(fN, vAl))
        elif isinstance(vAl, (str, bytes)):
            pAcKeT.extend(cReAtElEnGtH(fN, vAl))
    return pAcKeT

def eNcAeS(pT):
    pLaIn = bytes.fromhex(pT)
    kEy = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
    iV = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
    return AES.new(kEy, AES.MODE_CBC, iV).encrypt(pad(pLaIn, AES.block_size))

def eNcApI(pT):
    kEy = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
    iV = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
    pLaIn = bytes.fromhex(pT)
    return AES.new(kEy, AES.MODE_CBC, iV).encrypt(pad(pLaIn, AES.block_size)).hex()

def gEnNaMe(pRefix="RoMboX"):
    cHaRs = string.ascii_letters + string.digits
    return pRefix + "".join(random.choice(cHaRs) for _ in range(3)).upper()

def gEnPaSsWoRd(pRefix="15x3", lEn=9):
    cHaRs = string.ascii_letters + string.digits
    return f"{RoMboo}{''.join(random.choice(cHaRs) for _ in range(lEn)).upper()}-RoMboo15x3"

def eNcOdEsTr(oRiG):
    kS = [
        0x30, 0x30, 0x30, 0x32, 0x30, 0x31, 0x37, 0x30,
        0x30, 0x30, 0x30, 0x30, 0x32, 0x30, 0x31, 0x37,
        0x30, 0x30, 0x30, 0x30, 0x30, 0x32, 0x30, 0x31,
        0x37, 0x30, 0x30, 0x30, 0x30, 0x30, 0x32, 0x30
    ]
    eNc = ""
    for i in range(len(oRiG)):
        eNc += chr(ord(oRiG[i]) ^ kS[i % len(kS)])
    return {"open_id": oRiG, "f14": eNc}

def tOuNiCoDeEsC(s):
    return "".join(c if 32 <= ord(c) <= 126 else f"\\u{ord(c):04x}" for c in s)

def pArSeReSuLtS(pR):
    rD = {}
    for r in pR:
        fD = {"wt": r.wire_type}
        if r.wire_type == "varint":
            fD["data"] = r.data
        if r.wire_type == "string":
            fD["data"] = r.data
        if r.wire_type == "bytes":
            fD["data"] = r.data
        elif r.wire_type == "length_delimited":
            fD["data"] = pArSeReSuLtS(r.data.results)
        rD[r.field] = fD
    return rD

def pArSeRoOm(iT):
    try:
        pR = Parser().parse(iT)
        return json.dumps(pArSeReSuLtS(pR))
    except Exception as e:
        print(f"Parse Error: {e}")
        return None

def gEtLoGiNdAtA(jWt, pL, rEg):
    uRl = (
        "https://clientbp.ggpolarbear.com/GetLoginData"
        if rEg.lower() == "me"
        else f"{GeTuRl(rEg)}GetLoginData"
    )
    hEaDeRs = {
        "Expect": "100-continue",
        "Authorization": f"Bearer {jWt}",
        "X-Unity-Version": "2018.4.11f1",
        "X-GA": "v1 1",
        "ReleaseVersion": GlObAl_OB,
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 10; G011A Build/PI)",
        "Host": "clientbp.ggpolarbear.com",
        "Connection": "close",
        "Accept-Encoding": "gzip, deflate, br",
    }
    for aTt in range(3):
        try:
            rEs = requests.post(uRl, headers=hEaDeRs, data=pL, verify=False, timeout=12)
            rEs.raise_for_status()
            return json.loads(pArSeRoOm(rEs.content.hex()))
        except Exception as e:
            print(f"GetLoginData fail ({aTt+1}/3): {e}")
            time.sleep(2)
    return None

def gEtPaYlOaD(jWt, nAt, dAtE, rEsP, cOdE, nAmE, uId, pAsS, rEg):
    try:
        tPb = jWt.split(".")[1]
        tPb += "=" * ((4 - len(tPb) % 4) % 4)
        dP = json.loads(base64.urlsafe_b64decode(tPb).decode("utf-8"))
        nEiD = dP["external_id"]
        sMd5 = dP["signature_md5"]
        nOw = str(datetime.now())[:19]

        pL = b':\x071.111.2\xaa\x01\x02ar\xb2\x01 55ed759fcf94f85813e57b2ec8492f5c\xba\x01\x014\xea\x01@6fb7fdef8658fd03174ed551e82b71b21db8187fa0612c8eaf1b63aa687f1eae\x9a\x06\x014\xa2\x06\x014'
        pL = pL.replace(b"2023-12-24 04:21:34", nOw.encode())
        pL = pL.replace(b"15f5ba1de5234a2e73cc65b6f34ce4b299db1af616dd1dd8a6f31b147230e5b6", nAt.encode("UTF-8"))
        pL = pL.replace(b"4666ecda0003f1809655a7a8698573d0", nEiD.encode("UTF-8"))
        pL = pL.replace(b"7428b253defc164018c604a1ebbfebdf", sMd5.encode("UTF-8"))

        pByTeS = bytes.fromhex(eNcApI(pL.hex()))
        dAtA = gEtLoGiNdAtA(jWt, pByTeS, rEg)
        aCcId = "N/A"
        try:
            if dAtA and "1" in dAtA and "data" in dAtA["1"]:
                aCcId = str(dAtA["1"]["data"])
        except Exception:
            pass
        return {
            "data": dAtA, "response": rEsP, "status_code": cOdE,
            "name": nAmE, "uid": uId, "password": pAsS, "account_id": aCcId,
        }
    except Exception as e:
        print(f"gEtPaYlOaD Error: {e}")
        return None

def cHoOsErEgIoN(dAtA, jWt):
    hEaDeRs = {
        "Accept-Encoding": "gzip", "Content-Type": "application/x-www-form-urlencoded",
        "Expect": "100-continue", "Authorization": f"Bearer {jWt}",
        "X-Unity-Version": "2018.4.11f1", "X-GA": "v1 1", "ReleaseVersion": GlObAl_OB,
    }
    rEs = requests.post("https://loginbp.ggpolarbear.com/ChooseRegion", data=dAtA, headers=hEaDeRs, verify=False)
    return rEs.status_code

def lOgInSeRvEr(uId, pAsS, aT, oId, rEsP, cOdE, nAmE, rEg):
    hEaDeRs = {
        "Accept-Encoding": "gzip", "Authorization": "Bearer", "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded", "Expect": "100-continue",
        "Host": "loginbp.ggpolarbear.com", "ReleaseVersion": GlObAl_OB,
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 9; ASUS_I005DA Build/PI)",
        "X-GA": "v1 1", "X-Unity-Version": "2018.4.11f1",
    }
    pAyLoAd = (
        b'\x1a\x13\x32\x30\x32\x36\x2d\x30\x31\x2d\x31\x34\x20\x31\x35\x3a\x32\x36\x3a\x30\x39'
        b'\x22\x09\x66\x72\x65\x65\x20\x66\x69\x72\x65\x3a\x07\x31\x2e\x31\x32\x30\x2e\x33'
        b'\x42\x0a\x69\x4f\x53\x20\x31\x35\x2e\x38\x2e\x32\x4a\x08\x48\x61\x6e\x64\x68\x65\x6c\x64'
        b'\x52\x0e\x4f\x72\x61\x6e\x67\x65\x20\x54\x75\x6e\x69\x73\x69\x61\x5a\x04\x57\x49\x46\x49'
        b'\x60\xb6\x0a\x68\xee\x05\x72\x03\x33\x32\x36\x7a\x0d\x61\x72\x6d\x36\x34\x20\x7c\x20\x30\x20\x7c\x20\x32'
        b'\x80\x01\xd0\x0f\x8a\x01\x0d\x41\x70\x70\x6c\x65\x20\x41\x31\x30\x20\x47\x50\x55'
        b'\x92\x01\x05\x4d\x65\x74\x61\x6c'
        b'\x9a\x01\x2a\x41\x70\x70\x6c\x65\x7c\x34\x37\x36\x33\x42\x30\x36\x46\x2d\x31\x41\x46\x42'
        b'\x2d\x34\x39\x31\x46\x2d\x39\x43\x31\x39\x2d\x37\x46\x43\x46\x38\x42\x38\x30\x39\x32\x33\x30'
        b'\xa2\x01\x0e\x31\x30\x32\x2e\x31\x35\x32\x2e\x36\x33\x2e\x31\x33\x38'
        b'\xaa\x01\x05\x67\x70\x74\x2d\x62\x72'
        b'\xb2\x01\x20\x30\x35\x63\x32\x64\x30\x65\x38\x62\x32\x30\x36\x62\x34\x64\x37\x65\x39\x62'
        b'\x30\x32\x38\x62\x38\x34\x32\x62\x61\x32\x63\x61\x32'
        b'\xba\x01\x01\x34\xc2\x01\x08\x48\x61\x6e\x64\x68\x65\x6c\x64'
        b'\xca\x01\x09\x69\x50\x68\x6f\x6e\x65\x39\x2c\x33'
        b'\xea\x01\x40\x33\x32\x31\x62\x66\x36\x65\x31\x66\x64\x36\x63\x65\x37\x62\x32\x32\x64\x34'
        b'\x39\x64\x36\x35\x35\x38\x63\x31\x30\x63\x65\x31\x35\x38\x30\x30\x62\x66\x62\x33\x35\x39'
        b'\x64\x65\x37\x36\x63\x64\x30\x34\x32\x65\x65\x62\x66\x34\x32\x31\x39\x64\x63\x34\x61\x62\x65'
        b'\xf0\x01\x01\xf0\x03\xa1\xee\x01\xf8\x03\xbd\x1b\xb0\x04\x02\xc8\x04\x02\xe0\x04\x01'
        b'\xea\x04\x09\x49\x4f\x53\x44\x65\x76\x69\x63\x65\xf0\x04\x03\xf8\x04\x01'
        b'\x9a\x05\x07\x31\x2e\x31\x32\x30\x2e\x31\xa8\x05\x03\xb2\x05\x05\x54\x4d\x65\x74\x61\x6c'
        b'\xb8\x05\xff\x7f\xc0\x05\x04\xe0\x05\xca\xc8\x02\xea\x05\x03\x69\x6f\x73'
        b'\xf2\x05\x48\x4b\x71\x73\x48\x54\x38\x43\x6a\x38\x69\x6d\x33\x32\x57\x70\x5a\x44\x64\x59'
        b'\x2f\x6e\x51\x31\x58\x77\x43\x4c\x36\x55\x69\x2f\x32\x37\x48\x6e\x79\x6b\x32\x78\x34\x32'
        b'\x69\x41\x72\x68\x7a\x64\x61\x30\x75\x4f\x44\x56\x64\x74\x6c\x51\x36\x46\x45\x30\x54\x2f'
        b'\x52\x49\x7a\x6e\x6c\x70\x41\x3d\x3d'
        b'\x90\x06\x01\x9a\x06\x01\x34\xa2\x06\x01\x34'
        b'\xb2\x06\x0e\x60\x00\x17\x12\x72\x13\x59\x58\x21\x54\x5f\x12\x0d\x10\x09\x09\x09\x09\x09\x09\x09\x09\x09'
    )
    dAtA = pAyLoAd.replace(b'afcfbf13334be42036e4f742c80b956344bed760ac91b3aff9b607a610ab4390', aT.encode())
    dAtA = dAtA.replace(b'1d8ec0240ede109973f3321b9354b44d', oId.encode())
    fP = bytes.fromhex(eNcApI(dAtA.hex()))
    uRl = "https://loginbp.common.ggbluefox.com/MajorLogin" if rEg.lower() == "me" else "https://loginbp.ggpolarbear.com/MajorLogin"
    rEs = requests.post(uRl, headers=hEaDeRs, data=fP, verify=False)
    if rEs.status_code == 200 and len(rEs.text) >= 10:
        jR = pArSeRoOm(rEs.content.hex())
        pD = json.loads(jR)
        tOkEn = pD["8"]["data"]
        sDi = tOkEn.find(".", tOkEn.find(".") + 1)
        time.sleep(0.2)
        tOkEn = tOkEn[:sDi + 44]
        return gEtPaYlOaD(tOkEn, aT, 1, rEsP, cOdE, nAmE, uId, pAsS, rEg)

def uSeRlOgIn(uId, pAsS, aT, oId, rEsP, cOdE, nAmE, rEg):
    lAnG = GeTlAnG(rEg)
    lB = lAnG.encode("ascii")
    hEaDeRs = {
        "Accept-Encoding": "gzip", "Authorization": "Bearer", "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded", "Expect": "100-continue",
        "Host": "loginbp.ggpolarbear.com", "ReleaseVersion": GlObAl_OB,
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 9; ASUS_I005DA Build/PI)",
        "X-GA": "v1 1", "X-Unity-Version": "2018.4.11f1",
    }
    pAyLoAd = (
        b'\x1a\x132025-08-30 05:19:21"\tfree fire(\x01:\x081.114.13B2Android OS 9 / API-28'
        b' (PI/rel.cjw.20220518.114133)J\x08HandheldR\nATM MobilsZ\x04WIFI`\xb6\nh\xee\x05r\x03300z'
        b'\x1fARMv7 VFPv3 NEON VMH | 2400 | 2\x80\x01\xc9\x0f\x8a\x01\x0fAdreno (TM) 640'
        b'\x92\x01\rOpenGL ES 3.2\x9a\x01+Google|dfa4ab4b-9dc4-454e-8065-e70c733fa53f'
        b'\xa2\x01\x0e105.235.139.91\xaa\x01\x02' + lB +
        b'\xb2\x01 1d8ec0240ede109973f3321b9354b44d\xba\x01\x014\xc2\x01\x08Handheld'
        b'\xca\x01\x10Asus ASUS_I005DA'
        b'\xea\x01@afcfbf13334be42036e4f742c80b956344bed760ac91b3aff9b607a610ab4390'
        b'\xf0\x01\x01\xca\x02\nATM Mobils\xd2\x02\x04WIFI'
        b'\xca\x03 7428b253defc164018c604a1ebbfebdf'
        b'\xe0\x03\xa8\x81\x02\xe8\x03\xf6\xe5\x01\xf0\x03\xaf\x13\xf8\x03\x84\x07'
        b'\x80\x04\xe7\xf0\x01\x88\x04\xa8\x81\x02\x90\x04\xe7\xf0\x01\x98\x04\xa8\x81\x02\xc8\x04\x01'
        b'\xd2\x04=/data/app/com.dts.freefireth-PdeDnOilCSFn37p1AH_FLg==/lib/arm'
        b'\xe0\x04\x01\xea\x04_2087f61c19f57f2af4e7feff0b24d9d9|/data/app/com.dts.freefireth-PdeDnOilCSFn37p1AH_FLg==/base.apk'
        b'\xf0\x04\x03\xf8\x04\x01\x8a\x05\x0232\x9a\x05\n2019118692\xb2\x05\tOpenGLES2'
        b'\xb8\x05\xff\x7f\xc0\x05\x04\xe0\x05\xf3F\xea\x05\x07android'
        b'\xf2\x05pKqsHT5ZLWrYljNb5Vqh//yFRlaPHSO9NWSQsVvOmdhEEn7W+VHNUK+Q+fduA3ptNrGB0Ll0LRz3WW0jOwesLj6aiU7sZ40p8BfUE/FI/jzSTwRe2'
        b'\xf8\x05\xfb\xe4\x06\x88\x06\x01\x90\x06\x01\x9a\x06\x014\xa2\x06\x014'
        b'\xb2\x06"GQ@O\x00\x0e^\x00D\x06UA\x0ePM\r\x13hZ\x07T\x06\x0cm\\V\x0ejYV;\x0bU5'
    )
    dAtA = pAyLoAd.replace(b'afcfbf13334be42036e4f742c80b956344bed760ac91b3aff9b607a610ab4390', aT.encode())
    dAtA = dAtA.replace(b'1d8ec0240ede109973f3321b9354b44d', oId.encode())
    fP = bytes.fromhex(eNcApI(dAtA.hex()))
    uRl = "https://loginbp.common.ggbluefox.com/MajorLogin" if rEg.lower() == "me" else "https://loginbp.ggpolarbear.com/MajorLogin"
    rEs = requests.post(uRl, headers=hEaDeRs, data=fP, verify=False)
    if rEs.status_code == 200 and len(rEs.text) >= 10:
        if lAnG.lower() not in ["ar", "en"]:
            tOkEn = rEs.text[rEs.text.find("eyJhbGciOiJIUzI1NiIsInN2ciI6IiIsInR5cCI6IkpXVCJ9"):-1]
            if rEg.lower() == "cis":
                rEg = "RU"
            fByTeS = bytes.fromhex(eNcApI(cReAtEpRoTo({1: rEg}).hex()))
            if cHoOsErEgIoN(fByTeS, tOkEn) == 200:
                return lOgInSeRvEr(uId, pAsS, aT, oId, rEsP, cOdE, nAmE, rEg)
        else:
            tOkEn = rEs.text[rEs.text.find("eyJhbGciOiJIUzI1NiIsInN2ciI6IjEiLCJ0eXAiOiJKV1QifQ"):-1]
        sDi = tOkEn.find(".", tOkEn.find(".") + 1)
        time.sleep(0.2)
        tOkEn = tOkEn[:sDi + 44]
        return gEtPaYlOaD(tOkEn, aT, 1, rEsP, cOdE, nAmE, uId, pAsS, rEg)

def rEgMaJoR(aT, oId, f, uId, pAsS, rEg, nPfX="RoMboX"):
    nAmE = gEnNaMe(nPfX)
    hEaDeRs = {
        "Accept-Encoding": "gzip", "Authorization": "Bearer", "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded", "Expect": "100-continue",
        "Host": "loginbp.ggpolarbear.com", "ReleaseVersion": GlObAl_OB,
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 9; ASUS_I005DA Build/PI)",
        "X-GA": "v1 1", "X-Unity-Version": "2018.4.",
    }
    pAyLoAd = {1: nAmE, 2: aT, 3: oId, 5: 102000007, 6: 4, 7: 1, 13: 1, 14: f, 15: "en", 16: 1, 17: 1}
    bOdY = bytes.fromhex(eNcAeS(cReAtEpRoTo(pAyLoAd).hex()).hex())
    rEs = requests.post("https://loginbp.ggpolarbear.com/MajorRegister", headers=hEaDeRs, data=bOdY, verify=False)
    return uSeRlOgIn(uId, pAsS, aT, oId, rEs.content.hex(), rEs.status_code, nAmE, rEg)

def gEtToKeN(uId, pAsS, rEg, nPfX="H4XPC"):
    hEaDeRs = {
        "Accept-Encoding": "gzip", "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded",
        "Host": "100067.connect.garena.com",
        "User-Agent": "GarenaMSDK/4.0.19P8(ASUS_Z01QD ;Android 12;en;US;)",
    }
    bOdY = {
        "uid": uId, "password": pAsS,
        "response_type": "token", "client_type": "2",
        "client_secret": MaIn_KeY, "client_id": "100067",
    }
    rEs = requests.post("https://100067.connect.garena.com/oauth/guest/token/grant", headers=hEaDeRs, data=bOdY)
    oId = rEs.json()["open_id"]
    aT = rEs.json()["access_token"]
    rEs2 = eNcOdEsTr(oId)
    f = codecs.decode(tOuNiCoDeEsC(rEs2["f14"]), "unicode_escape").encode("latin1")
    return rEgMaJoR(aT, oId, f, uId, pAsS, rEg, nPfX)

def cReAtEaCc(rEg, rEtRy=0, nPfX="RoMboX", pPfX="15x3"):
    if rEtRy >= 10:
        return None
    pAsS = gEnPaSsWoRd(pPfX)
    dAtA = f"password={pAsS}&client_type=2&source=2&app_id=100067"
    sIg = hmac.new(MaIn_KeY, dAtA.encode("utf-8"), hashlib.sha256).hexdigest()
    hEaDeRs = {
        "User-Agent": "GarenaMSDK/4.0.19P8(ASUS_Z01QD ;Android 12;en;US;)",
        "Authorization": "Signature " + sIg,
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept-Encoding": "gzip",
        "Connection": "Keep-Alive",
    }
    try:
        rEs = requests.post("https://100067.connect.garena.com/oauth/guest/register", headers=hEaDeRs, data=dAtA, timeout=10)
        if rEs.status_code != 200:
            time.sleep(1)
            return cReAtEaCc(rEg, rEtRy + 1, nPfX, pPfX)
        uId = rEs.json()["uid"]
        return gEtToKeN(uId, pAsS, rEg, nPfX)
    except Exception:
        time.sleep(1)
        return cReAtEaCc(rEg, rEtRy + 1, nPfX, pPfX)

if __name__ == "__main__":
    cLeAr()
    HeAdEr()

    rEg = input("CHOSE YOU REGION (ME BD IND etc etc) ---> ").strip().upper()
    nPfX = input("GIVE ME NAME PREFIX : ").strip() or "H4XPC"
    pPfX = input("GIVE ME THE PASSWORD PREFIX : ").strip() or "H4X"
    cNt = input("How much do you want from the account ---» ").strip()
    cNt = int(cNt) if cNt.isdigit() else 10
    print()

    oUtFiLe = "accounts.txt"
    sUcCeSs = 0
    fAiLeD = 0
    sTaRt = time.time()

    print(f"HMM OK")
    print(f"Starting — {cNt} accounts — Region: {rEg}")
    print("")

    for i in range(1, cNt + 1):
        try:
            rEs = cReAtEaCc(rEg, nPfX=nPfX, pPfX=pPfX)
            if rEs is None:
                fAiLeD += 1
                eLaP = time.time() - sTaRt
                sPeEd = (sUcCeSs + fAiLeD) / eLaP if eLaP > 0 else 0
                print(f"[{i}/{cNt}] FAIL — None  S:{sUcCeSs} F:{fAiLeD}  {sPeEd:.2f}/s")
                continue

            cOdE = rEs.get("status_code", 0)
            uId = rEs.get("uid", "N/A")
            pAsS = rEs.get("password", "N/A")
            nAmE = rEs.get("name", "N/A")
            aCcI = rEs.get("account_id", "N/A")

            eLaP = time.time() - sTaRt
            sPeEd = (sUcCeSs + fAiLeD) / eLaP if eLaP > 0 else 0

            if cOdE == 200:
                sUcCeSs += 1
                with open(oUtFiLe, "a") as f:
                    f.write(f"{nAmE}|{pAsS}|{uId}|{aCcI}\n")
                print(f"[{i}/{cNt}] OK  UID:{uId}  PW:{pAsS}  Name:{nAmE}  {sPeEd:.2f}/s")
            else:
                fAiLeD += 1
                print(f"[{i}/{cNt}] FAIL  Status:{cOdE}  S:{sUcCeSs} F:{fAiLeD}  {sPeEd:.2f}/s")

        except Exception as e:
            fAiLeD += 1
            print(f"[{i}/{cNt}] ERR — {e}")

    eLaP = time.time() - sTaRt
    print("")
    print(f"DONE  Success:{sUcCeSs}  Failed:{fAiLeD}  Time:{eLaP:.1f}s")
    print(f"Saved to: {oUtFiLe}")
    print("")