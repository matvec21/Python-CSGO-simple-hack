import psutil
import win32gui, win32api, win32con, struct, pygame, os
from threading import Thread
from pymem.process import module_from_name
import requests as rq
from time import sleep
from keyboard import is_pressed; is_pressed('a')
from numpy import deg2rad, linalg, array
from random import randint
from time import time

from structures import *

from ctypes import wintypes
import win32security

print('''
.__ .__ ._..  ..___.___.  .  ..__..__ .__..___..   ,
[__)[__) | \  /[__   |    |_/ |  |[ __|  |  |   \./
|   |  \_|_ \/ [___  |    |  \|__|[_./|__|  |    |
                                                    ''')

class PLAYER:
    def __init__(self, addr, id):
        self.addr = addr
        self.id = id
        self.gindex = ReadProcessMemory(self.addr + m_iGlowIndex, 1)
        self.gentity = glow_obj + self.gindex * 0x38
        self.bone_base = ReadProcessMemory(self.addr + m_dwBoneMatrix)
    def getPos(self):
        x = struct.unpack(">f", ReadProcessMemory(self.addr + m_vecOrigin).to_bytes(4, byteorder ='big'))[0]
        y = struct.unpack(">f", ReadProcessMemory(self.addr + m_vecOrigin + 0x4).to_bytes(4, byteorder ='big'))[0]
        z = struct.unpack(">f", ReadProcessMemory(self.addr + m_vecOrigin + 0x8).to_bytes(4, byteorder ='big'))[0]
        return (x,y,z)
    def getTeam(self):
        return ReadProcessMemory(self.addr + m_iTeamNum)
    def getDormant(self):
        return ReadProcessMemory(self.addr + m_bDormant)
    def getHealth(self):
        return ReadProcessMemory(self.addr + m_iHealth, 1)
    def getEyePos(self):
        orX = struct.unpack(">f", ReadProcessMemory(self.addr + m_vecOrigin).to_bytes(4, byteorder ='big'))[0]
        orY = struct.unpack(">f", ReadProcessMemory(self.addr + m_vecOrigin + 4).to_bytes(4, byteorder ='big'))[0]
        orZ = struct.unpack(">f", ReadProcessMemory(self.addr + m_vecOrigin + 8).to_bytes(4, byteorder ='big'))[0]

        ofX = struct.unpack(">f", ReadProcessMemory(self.addr + m_vecViewOffset).to_bytes(4, byteorder ='big'))[0]
        ofY = struct.unpack(">f", ReadProcessMemory(self.addr + m_vecViewOffset + 4).to_bytes(4, byteorder ='big'))[0]
        ofZ = struct.unpack(">f", ReadProcessMemory(self.addr + m_vecViewOffset + 8).to_bytes(4, byteorder ='big'))[0]

        return ((orX + ofX), (orY + ofY), (orZ + ofZ))
    def getBonePos(self, index):
        x = struct.unpack(">f", ReadProcessMemory(self.bone_base + 0x30 * index + 0x0C).to_bytes(4, byteorder ='big'))[0]
        y = struct.unpack(">f", ReadProcessMemory(self.bone_base + 0x30 * index + 0x1C).to_bytes(4, byteorder ='big'))[0]
        z = struct.unpack(">f", ReadProcessMemory(self.bone_base + 0x30 * index + 0x2C).to_bytes(4, byteorder ='big'))[0]
        return (x,y,z)

def ReadProcessMemory(lpBaseAddress, byte=4, string=0):
    if not string:
        if byte==4: ReadBuffer = ctypes.c_uint()
        elif byte==1: ReadBuffer = ctypes.c_uint8()
        try: ctypes.windll.kernel32.ReadProcessMemory(hProcess,lpBaseAddress,ctypes.byref(ReadBuffer),ctypes.sizeof(ReadBuffer),ctypes.c_ulong(0))
        except: return 0
        return ReadBuffer.value
    else:
        buffer = ''
        for i in range(128): buffer+=' '
        buffer = ctypes.c_char_p(buffer.encode())
        if ctypes.windll.kernel32.ReadProcessMemory(hProcess, lpBaseAddress, buffer, 50, ctypes.byref(ctypes.c_ulong(0))):
            ctypes.memmove(ctypes.byref(ctypes.c_int()), buffer, ctypes.sizeof(ctypes.c_int()))
            try: return buffer.value.decode()
            except: return '...'

def WriteProcessMemory(address, data, byte=4):
    if type(data) is int:
        if byte==4: writeBuffer = ctypes.c_uint(data)
        elif byte==1: writeBuffer = ctypes.c_uint8(data)
        ctypes.windll.kernel32.WriteProcessMemory(hProcess, address, ctypes.byref(writeBuffer), ctypes.sizeof(writeBuffer), ctypes.c_ulong(0))
    elif type(data) is str:
        c_data = ctypes.c_char_p(data.encode())
        ctypes.windll.kernel32.WriteProcessMemory(hProcess, address, c_data, len(data), ctypes.byref(ctypes.c_ulong(0)))
    elif type(data) is float:
        data = int.from_bytes(struct.pack("f", data), byteorder='little', signed=False)
        if byte==4: data = ctypes.c_uint(data)
        elif byte==1: data = ctypes.c_uint8(data)
        ctypes.windll.kernel32.WriteProcessMemory(hProcess, address, ctypes.byref(data), ctypes.sizeof(data), ctypes.c_ulong(0))

def OpenProcess(dwProcessId):
    dwDesiredAccess = (0x0400 | 0x0008 | 0x0010 | 0x0020)
    hProcess = ctypes.windll.kernel32.OpenProcess(dwDesiredAccess, False, dwProcessId)
    return hProcess if hProcess else None

def get_data():
    global players, local, m_dwEngineState, glow_obj

    m_dwEngineState = ReadProcessMemory(dwEngine + dwClientState)
    glow_obj        = ReadProcessMemory(dwClient + dwGlowObjectManager)
    local_addr = ReadProcessMemory(dwClient + dwLocalPlayer)
    local_id   = ReadProcessMemory(local_addr + 0x64)
    local      = PLAYER(local_addr,local_id)
    players1   = []
    for i in range(64):
        addr   = ReadProcessMemory(dwClient + dwEntityList + 0x10 * i)
        if addr == 0 or addr == local_addr: continue
        players1.append(PLAYER(addr,i+1))
    players    = players1

def getId(addr):
    vt = ReadProcessMemory(addr + 0x8)
    fn = ReadProcessMemory(vt + 2 * 0x4)
    cls = ReadProcessMemory(fn + 0x1)
    clsn = ReadProcessMemory(cls + 8)
    return ReadProcessMemory(cls + 20)

def inject():
    global hProcess, dwClient, dwEngine, float_255, float_1

    pid = 0
    for i in psutil.process_iter(attrs=['pid', 'name']):
        if i.info['name'] == 'csgo.exe':
            pid = i.info['pid']
            break
    print('pid -', pid)
    if pid == 0: return

    hProcess  = OpenProcess(pid)
    dwClient  = module_from_name(hProcess, "client.dll").lpBaseOfDll
    dwEngine  = module_from_name(hProcess, "engine.dll").lpBaseOfDll
    float_255 = int.from_bytes(struct.pack("f", float(255)), byteorder='little', signed=False)
    float_1 = int.from_bytes(struct.pack("f", float(255)), byteorder='little', signed=False)

    main()

def main():
    while 1:
        get_data()
        for i in players:
            if i.getHealth() <= 0 or i.getDormant() != 0 or i.getTeam() == local.getTeam():
                continue
            WriteProcessMemory(i.gentity + 0x8, int.from_bytes(struct.pack("f", float(1 - i.getHealth() / 100) * 0.005), byteorder='little', signed=False))
            WriteProcessMemory(i.gentity + 0xC, int.from_bytes(struct.pack("f", float(i.getHealth() / 100) * 0.005), byteorder='little', signed=False))
            WriteProcessMemory(i.gentity + 0x10, 0)
            WriteProcessMemory(i.gentity + 0x14, float_1)
            WriteProcessMemory(i.gentity + 0x28, 1, 1)
            WriteProcessMemory(i.gentity + 0x29, 0, 1)
        sleep(0.001)

if __name__ == '__main__':
    inject()
