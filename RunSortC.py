import numpy
import openpyxl as xl

runners_wb = xl.load_workbook('Leaderboard.xlsx')
runners_sheet = runners_wb.active

with open('test.npy', 'rb') as f:
    runsArray = numpy.load(f, allow_pickle=True)

runnersArray = {"": 0}

category_map = {
    'rklx8pnk': {
        'rqvvyeyq': 'pop1anyDOS',
        '4qyxp34l': 'pop1anyDOSNMG',
        '5le2xv6l': 'pop1anyNES',
        '81w2ve51': 'pop1anyAppleII',
        '81wm0j5q': 'pop1anyTG16',
        'zqo50dpl': 'pop1anyGBC',
        'p12z2m41': 'pop1anySMS',
        '81pdo5v1': 'pop1anyAmiga',
        '810y2o5l': 'pop1anyMD',
        'klrv7woq': 'pop1anyGenesis',
    },
    'ndx9xq5d': {
        'klrnw4w1': 'pop1anyLS',
        '21dr7ggq': 'pop1anyLSNMG',
    },
    'wkpq95gd': {
        '21ggx3m1': 'pop1hundo',
        'jqz40mml': 'pop1hundoNMG',
    },
    'mkeloznd': 'pop1pacifist',
    'wdmvjyod': 'pop1istaria',
    '9kv8ww8d': 'pop1RPR',
    'vdomz5y2': 'pop1SNESanyNW',
    '8241l8m2': 'pop1SNESany',
    'wkpm95gk': 'pop1SNESanyNGS',
    'w20go3zk': 'pop1SNESSR',
    'mkev0xx2': 'pop1SNES30AP',
    '5dw9l1n2': 'pop1SNESTQoL',
    'wdmxp4ek': 'pop1SNESEvol',
    'vdo8eo6k': 'pop1SNESTDC',
    'jdrpw3x2': 'pop2any',
    'jdz7lxvk': 'pop3dany',
    'z27zlok0': 'pop3danyAT',
    'rklv09qd': 'popanany',
    'zd3xnrdn': {
        '21d5m3le': 'popsotACZip',
        '5q8pmrld': 'popsotACZipl',
        '5leygm1o': 'popsotACNMG'
    },
    'xd1v9wd8': {
        '4qy963l7': 'popsotanyZip',
        'mln926qp': 'popsotanyZipl',
        '810prjlv': 'popsotanyNMG'
    },
    'zd3lmz8d': {
        '013w9krq': 'popsothundoZip',
        'rqv6v2rl': 'popsothundoNMG'
    },
    '02q0gjky': 'popsotGBAany',
    '02qnm92y': {
        '0q5mvvlp': 'popwwanyZip',
        '4lxk5g12': 'popwwanyZipl',
        'zqo7k51y': 'popwwanyNMG'
    },
    'wkp550dr': {
        '013ydrl5': 'popwwTEZip',
        '5lexv6qo': 'popwwTEZipl',
        'rqvngr16': 'popwwTENMG'
    },
    'mke9qpjd': {
        '21gy9d61': 'popwwACNMG'
    },
    '9kvoge82': {
        'jqzkge2q': 'popwwAChZipl',
        'xqk56vnq': 'popwwAChNMG'
    },
    'wdmx13ok': {
        'jq63v07q': 'popwwAAZip'
    },
    '5dw11nkg': {
        'p12p0vqx': 'popt2tanyZip',
        '81w2wm14': 'popt2tanyZipl',
        '81p25el7': 'popt2tanyNMG'
    },
    'n2yvvm2o': {
        '810y85lv': 'popt2tAPZip',
        '9qjorgl4': 'popt2tAPZipl',
        'rqvyeyq6': 'popt2tAPNMG'
    },
    'zd3xvzrd': {
        '81wwzv51': 'popt2tPSPUSNMG'
    },
    '9d8pn3wk': 'popclassicany',
    'xd1rv6zk': {
        'jqzvpd4l': 'pop2k8anySt',
        'gq793ndl': 'pop2k8anyNMG'
    },
    'z276g30d': 'pop2k8AS',
    'zd30xped': 'pop2k8Epilougeany',
    'zd366lyd': 'pop2k8Hacked',
    'xd170vwd': 'pop2k8anyDupe',
    '9kv74gjk': {
        '21go0xmq': 'poptfkanyCon',
        'gq7z37y1': 'poptfkanyEmu'
    },
    'wdm4o54d': {
        'zqomxg51': 'poptfsanySt',
        'jqzxo941': 'poptfsanyNEG',
        '013w9jrq': 'poptfsanyNMG'
    },
    'w201mqzk': 'poptfsPSPany',
    'zd3l4vnd': {
        'xqkr6ey1': 'poptfsWiianyNG',
        'gq7nz5y1': 'poptfsWiianyNGP'
    },
    '9kvj3q0k': {
        '81wr08ml': 'poptfsDSanyCon',
        'zqo2vn5l': 'poptfsDSanyEmu'
    },
    'wk67pnxd': 'mobileHA',
    'mkerym6d': 'mobileSnFR',
    '9kvmp78k': 'mobileSoT',
    'rklqxvn2': 'mobileWW',
    'ndxmj7r2': 'mobileT2T',
    'vdoo0mvd': 'mobileClassic',
    'w20wpv5d': 'mobile2k8',
    'wdmwzlo2': 'mobileTFS',
    'rklxvvqk': {
        'jq68rvlm0q503m1p': 'multiSTanyZip',
        'jq68rvlm4lxj62q2': 'multiSTanyZipl',
        'jq68rvlm814nw0ld': 'multiSTanyNMG',
        '81w6oml40q503m1p': 'multiSTCompZip',
        '81w6oml44lxj62q2': 'multiSTCompZipl',
        '81w6oml4814nw0ld': 'multiSTCompNMG'
    }
}

unique_lists = {
    list_name: [] if isinstance(sublist, dict) else []
    for sublist in category_map.values()
    for list_name in (sublist.values() if isinstance(sublist, dict) else [sublist])
}

for run in runsArray:
    category = run.get('category')
    subcategory = run.get('subcat')
    if category in category_map:
        if type(category_map[category]) == str:
            list_name = category_map[category]
            unique_lists[list_name].append(run)
        elif type(category_map[category]) == dict:
            for item in category_map[category]:
                if item in subcategory:
                    list_name = category_map[category][item]
                    unique_lists[list_name].append(run)


def allotPoints(catArray):
    catArray = sorted(catArray, key=lambda d: d['time'])
    points = len(catArray)
    for j in catArray:
        if j['runner'] in runnersArray.keys():
            runnersArray[j['runner']] += points
            points -= 1
        else:
            runnersArray[j['runner']] = points
            points -= 1


def calcPoints(catArray, runner):
    catArray = sorted(catArray, key=lambda d: d['time'])
    points = len(catArray)
    runnerpoints = 0
    for j in catArray:
        if j['runner'] == runner:
            runnerpoints += points
        points -= 1
    return runnerpoints


for item in unique_lists:
    allotPoints(unique_lists[item])

sorted_array = sorted(runnersArray.items(), key=lambda kv: kv[1], reverse=True)

runnercount = 0
for i in sorted_array:
    runners_sheet.cell(row=runnercount+4, column=1).value = i[0]
    runners_sheet.cell(row=runnercount+4, column=2).value = i[1]
    column_count = 3
    for item in unique_lists:
        runners_sheet.cell(row=runnercount+4, column=column_count).value = calcPoints(unique_lists[item], i[0])
        column_count+=1
    runnercount += 1

runners_wb.save('Leaderboard.xlsx')
