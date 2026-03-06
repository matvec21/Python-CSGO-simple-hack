import math, io, ctypes
import json

offsets=json.load(open('csgo.json', 'r'))
#text=rq.get('https://raw.githubusercontent.com/frk1/hazedumper/master/csgo.cs').text[161:200]
#print()
#print(text)
#print(open('csgo.cs', 'r').read()[241:300])
#exit()
#text=open('csgo.cs', 'r').read()[161:-33].replace(';','').replace('\n    }\n    public static class signatures\n    {','').split('\n        public const Int32 ')
#for i in text: offsets[i.split(' = ')[0]]=int(i.split(' = ')[1],0)
#print(offsets)
#del offsets['        public const Int32 cs_gamerules_data']
for i in offsets['netvars']: exec(i+'='+str(offsets['netvars'][i]))
for i in offsets['signatures']: exec(i+'='+str(offsets['signatures'][i]))
#weapons_image = Image.open(io.BytesIO(rq.get('https://i.imgur.com/fbu8awb.png').content))

byte2weapon      = {
    0:'None',
	1:'Deagle',
	2:'Dual Berettas',
	3:'FiveSeveN',
	4:'Glock18',
	5:'P228',
    61:'USP-S',
	262205:'USP-S',
    6:'USP',
	7:'AK47',
	8:'AUG',
	9:'AWP',
	10:'FAMAS',
	11:'G3SG1',
	13:'Galil Ar',
	14:'M249',
	16:'M4A4',
	17:'MAC10',
	19:'P90',
	21:'SG550',
	24:'UMP45',
	25:'XM1014',
	26:'PP-Bizon',
	27:'MAG7',
	28:'Negev',
	29:'Sawed-Off',
	30:'Tec9',
	31:'Taser',
	32:'P2000',
	33:'MP7',
	34:'MP9',
	35:'Nova',
	36:'P250',
	38:'SCAR20',
	39:'SG556',
	40:'SSG08',
	41:'Knifegg',
	42:'Knife',
    59:'Knife',
	43:'Flashbang',
	44:'Hegrenade',
	45:'Smokegrenade',
	46:'Molotov',
	47:'Decoy',
	48:'Incgrenade',
	49:'C4',
    60:'M4A1-S',
    262204:'M4A1-S',
    262207:'CZ75',
    63:'CZ75',
    262208:'Revolver',
    64:'Revolver'}
byte2ammo        = {
    0:1,
	1:7,
	2:30,
	3:20,
	4:20,
	5:1,
    61:12,
	262205:12,
    6:12,
	7:30,
	8:30,
	9:10,
	10:25,
	11:20,
	13:35,
	14:100,
	16:30,
	17:30,
	19:50,
	21:1,
	24:25,
	25:7,
	26:64,
	27:5,
	28:150,
	29:7,
	30:18,
	31:1,
	32:13,
	33:30,
	34:30,
	35:8,
	36:13,
	38:20,
	39:30,
	40:10,
	41:1,
	42:1,
    59:1,
	43:1,
	44:1,
	45:1,
	46:1,
	47:1,
	48:1,
	49:1,
    60:25,
    262204:25,
    262207:12,
    63:12,
    262208:8,
    64:8}
byte2weapon_area = {
    0:(0,0,1,1),
	1:(10,10,80,51),
	2:(86,11,199,51), #ХЗ
	3:(205,10,261,52),
	4:(206, 11, 54+206, 39+11),
	5:(205,10,261,52),
    61:(9,431,115,471),
	262205:(9,431,115,471),
    6:(9,431,115,471),
	7:(337,7,464,53),
	8:(472, 9, 105+472, 44+9),
	9:(8,72,167,109),
	10:(170,68,275,115),
	11:(278,69,411,111),
	13:(411,68,555,113),
	14:(450,370,573,413),
	16:(10,129,132,180),
	17:(297,127,358,175),
	19:(5,310,104,355),
	21:(241,309,363,355),
	24:(421,129,533,173),
	25:(6,193,136,233),
	26:(137,189,261,233),
	27:(263,194,353,232),
	28:(356,187,466,234),
	29:(469,197,589,229),
	30:(122,430,181,471),
	31:(83,250,141,294),
	32:(268,11,331,51),
	33:(205,249,273,295),
	34:(277,250,372,292),
	35:(376,255,507,292),
	36:(145,251,201,293),
	38:(106,312,237,350),
	39:(240,310,360,354),
	40:(364,309,516,353),
	41:(345,376,445,405),
	42:(348,380,96+348,22+380),
    59:(348,380,96+348,22+380),
	43:(112,372,132,411),
	44:(137,373,167,410),
	45:(171,372,193,411),
	46:(194,371,225,411),
	47:(229,368,268,409),
	48:(271,372,294,409),
	49:(296,377,340,406),
    60:(135,129,293,172),
    262204:(135,129,293,172),
    262207:(9,251,80,294),
    63:(9,251,80,294),
    262208:(185,429,268,474),
    64:(185,429,268,474)}
byte2rank        = [
    "Unranked",
    "Silver I",
    "Silver II",
    "Silver III",
    "Silver IV",
    "Silver Elite",
    "Silver Elite Master",
    "Gold Nova I",
    "Gold Nova II",
    "Gold Nova III",
    "Gold Nova Master",
    "Master Guardian I",
    "Master Guardian II",
    "Master Guardian Elite",
    "Distinguished Master Guardian",
    "Legendary Eagle",
    "Legendary Eagle Master",
    "Supreme Master First Class",
    "The Global Elite"]
boneid4name      = [
    'HITBOX_HEAD',
    'HITBOX_NECK',
    'HITBOX_LOWER_NECK',
    'HITBOX_PELVIS',
    'HITBOX_BODY',
    'HITBOX_THORAX',
    'HITBOX_CHEST',
    'HITBOX_UPPER_CHEST',
    'HITBOX_RIGHT_THIGH',
    'HITBOX_LEFT_THIGH',
    'HITBOX_RIGHT_CALF',
    'HITBOX_LEFT_CALF',
    'HITBOX_RIGHT_FOOT',
    'HITBOX_LEFT_FOOT',
    'HITBOX_RIGHT_HAND',
    'HITBOX_LEFT_HAND',
    'HITBOX_RIGHT_UPPER_ARM',
    'HITBOX_RIGHT_FOREARM',
    'HITBOX_LEFT_UPPER_ARM',
    'HITBOX_LEFT_FOREARM',
    'HITBOX_MAX']
'''LumpTypes        = {
        'LUMP_NODES':     5 ,
        'LUMP_LEAFS':     10,
        'LUMP_FACES':     7 ,
        'LUMP_EDGES':     12,
        'LUMP_SURFEDGES': 13,
        'LUMP_LEAFFACES': 16,
        'LUMP_VERTICES':  3 ,
        'LUMP_PLANES':    1 ,
        'LUMP_MODELS':    14}

class Vector3(ctypes.Structure):
    _fields_ = [("x", ctypes.c_float),("y", ctypes.c_float),("z", ctypes.c_float)]
    def __init__(self, x=0, y=0, z=0): self.x,self.y,self.z = x,y,z
    def length(self): return math.sqrt(self.x * self.x + self.y * self.y + self.z * self.z)
    def dot_product(self, dot): return self.x * dot.x + self.y * dot.y + self.z * dot.z
    def distance_from(self, other): return math.sqrt(((self.x - other.x) ** 2) + ((self.y - other.y) ** 2) + ((self.z - other.z) ** 2))
    def normalize(self):
        size = self.length()
        if size != 0:
            self.x /= size
            self.y /= size
            self.z /= size
    def get(self, id):
        if id == 0: return self.x
        elif id == 1: return self.y
        elif id == 2: return self.z
    def __add__(self, other): return Vector3(self.x + other.x, self.y + other.y, self.z + other.z)
    def __sub__(self, other): return Vector3(self.x - other.x, self.y - other.y, self.z - other.z)
    def __iadd__(self, other):
        self.x += other.x
        self.y += other.y
        self.z += other.z
        return self
    def __truediv__(self, other):
        if isinstance(other, Vector3):  # Vector division
            self.x /= other.x
            self.y /= other.y
            self.z /= other.z
        elif isinstance(other, int):  # Divide by a sigle number
            if other != 0:
                self.x /= other
                self.y /= other
                self.z /= other
        return self
    def __mul__(self, other):
        if isinstance(other, Vector3):  # Vector division
            self.x *= other.x
            self.y *= other.y
            self.z *= other.z
        elif isinstance(other, int) or isinstance(other, float):  # Divide by a sigle number
            if other != 0:
                self.x *= other
                self.y *= other
                self.z *= other
        return self
class lump_t(ctypes.Structure):
    _fields_ = [("fileofs", ctypes.c_int),
                ("filelen", ctypes.c_int),
                ("version", ctypes.c_int),
                ("fourCC", ctypes.c_char * 4)]
class dheader_t(ctypes.Structure):
    _fields_ = [("ident", ctypes.c_int),
                ("version", ctypes.c_int),
                ("lumps", lump_t * 64),
                ("mapRevision", ctypes.c_int)]
class dplane_t(ctypes.Structure):
    _fields_ = [("normal", Vector3),
                ("dist", ctypes.c_float),
                ("type", ctypes.c_int)]
class dnode_t(ctypes.Structure):
    _fields_ = [("planenum", ctypes.c_int),
                ("children", ctypes.c_int * 2),
                ("mins", ctypes.c_short * 3),
                ("maxs", ctypes.c_short * 3),
                ("firsface", ctypes.c_ushort),
                ("numfaces", ctypes.c_ushort),
                ("area", ctypes.c_short)]
class dleaf_t(ctypes.Structure):
    _fields_ = [("contents", ctypes.c_int),
                ("cluster", ctypes.c_short),
                ("pad_bitfields", ctypes.c_byte * 2),  # it's a pain in the ass to add bit fields with CTYPES, the two bit fields used on this struct add to a total of 16 bits so we just use 2 bytes
                ("mins", ctypes.c_short * 3),
                ("maxs", ctypes.c_short * 3),
                ("firstleafface", ctypes.c_ushort),
                ("numleaffaces", ctypes.c_ushort),
                ("firstleafbrush", ctypes.c_ushort),
                ("numleafbrushes", ctypes.c_ushort),
                ("leafWaterDataID", ctypes.c_short)]
class dface_t(ctypes.Structure):
    _fields_ = [('planenum', ctypes.c_ushort),
                ('side', ctypes.c_int),
                ('onNode', ctypes.c_int),
                ('firstedge', ctypes.c_int),
                ('numedges', ctypes.c_short),
                ('texinfo', ctypes.c_short ),
                ('dispinfo', ctypes.c_short),
                ('surfaceFogVolumeID', ctypes.c_short),
                ('styles', ctypes.c_int * 4),
                ('lightofs', ctypes.c_int),
                ('area', ctypes.c_float),
                ('lightmapTextureMinsInLuxels', ctypes.c_int * 2),
                ('lightmapTextureSizeInLuxels', ctypes.c_int * 2),
                ('origFace', ctypes.c_int),
                ('numPrims', ctypes.c_ushort),
                ('firstPrimID', ctypes.c_ushort),
                ('smoothingGroups', ctypes.c_ushort)]'''
