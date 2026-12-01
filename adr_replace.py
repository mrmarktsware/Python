import re
import sys



def process(filepath):

    print(filepath)

    with open(filepath, 'r') as file:
        data = file.read()
        data = data.replace(' :',':')
        data = data.replace(': ',':')
        data = data.replace('|1|','|')
        data = data.replace('|0|','|')
        data = data.replace(' ,',',')
        data = data.replace('  ',' ')
        data = data.replace('@@','@')
        data = data.replace('||','|')
        data = data.replace(': ', ':')
        data = data.replace('[[', '\n[[')
        data = data.replace('\n\n', '\n')

        p=re.compile('[:][0-9][0-9][0-9][0-9][0-9][0-9][0-9][|]')
        data=re.sub(p,'',data)

        p=re.compile('[:][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][|]')
        data=re.sub(p,'',data)

        p=re.compile('[0-9][0-9][:][0-9][:][0-9][:][0-9][:][0-9][0-9]')
        data=re.sub(p,'',data)

        p=re.compile('[0-9][0-9][:][0-9][:][0-9][:][0-9][0-9][:][0-9][0-9]')
        data=re.sub(p,'',data)

        p=re.compile('[0-9][0-9][:][0-9][:][0-9][0-9][:][0-9][:][0-9][0-9]')
        data=re.sub(p,'',data)

        p=re.compile('[0-9][0-9][0-9][:][0-9][:][0-9][0-9][0-9][|]')
        data=re.sub(p,'',data)

        p=re.compile('[|][0-9][0-9][0-9][|]')
        data=re.sub(p,'',data)

        p=re.compile('[|][0-9][0-9][|]')
        data=re.sub(p,'',data)

        p=re.compile('[|][0-9][|]')
        data=re.sub(p,'',data)

        p=re.compile('[\n][0-9][0-9][0-9][0-9][0-9][0-9][|]')
        data=re.sub(p,'\n',data)

        p=re.compile('[\n][0-9][0-9][0-9][0-9][0-9][|]')
        data=re.sub(p,'\n',data)

        p=re.compile('[\n][0-9][0-9][0-9][0-9][|]')
        data=re.sub(p,'\n',data)

        p=re.compile('[\n][0-9][0-9][0-9][|]')
        data=re.sub(p,'\n',data)

        p=re.compile('[\n][0-9][0-9][|]')
        data=re.sub(p,'\n',data)

        p=re.compile('[\n][0-9][|]')
        data=re.sub(p,'\n',data)

        p=re.compile('[/[][/[]]')
        data=re.sub(p,'\n[',data)

        p=re.compile('[\n][| ;,-_]')
        data=re.sub(p,'\n',data)

        p=re.compile('[| @:,][\n]')
        data=re.sub(p,'\n',data)

        p=re.compile('[|][0-9][0-9][0-9][:][0-9][:][0-9][0-9][0-9][\n]')
        data=re.sub(p,'|\n',data)

        data = data.replace('::', ':')

        p = re.compile('[|][0-9][0-9][0-9][0-9][:][0-9][0-9][0-9][0-9][\n]')
        data = re.sub(p, '|\n', data)

        p = re.compile('[|][:][0-9][0-9][0-9][0-9][0-9][0-9][0-9][\n]')
        data = re.sub(p, '|\n', data)

        p = re.compile('[0-9][0-9][:][0-9][0-9][:][0-9][:][0-9][0-9][:][0-9][0-9][:][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][\n]')
        data = re.sub(p, '|\n', data)

        p = re.compile('[0-9][0-9][:][0-9][0-9][:][0-9][:][0-9][0-9][:][0-9][0-9][0-9][\n]')
        data = re.sub(p, '|\n', data)

        p = re.compile('[|][:][0-9][0-9][0-9][0-9][0-9][0-9][0-9][\n]')
        data = re.sub(p, '|\n', data)

        p = re.compile('[0-9][0-9][:][0-9][0-9][:][0-9][:][0-9][0-9][:][0-9][0-9]')
        data = re.sub(p, '|', data)

        p = re.compile('[0-9][0-9][:][0-9][0-9][:][0-9][:][0-9][0-9][:][0-9][0-9][0-9][:][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]')
        data = re.sub(p, '|', data)

        p = re.compile('[:][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]')
        data = re.sub(p, '|', data)

        p = re.compile('[0-9][0-9][0-9][:][0-9][:][0-9][:][0-9][:][0-9][:][0-9][:][0-9][0-9][0-9]')
        data = re.sub(p, '|', data)

        p = re.compile('[|][0-9][0-9][\n]')
        data = re.sub(p, '|\n', data)

        p = re.compile('[|][0-9][\n]')
        data = re.sub(p, '|\n', data)

        p = re.compile('[:][0-9][0-9][0-9][0-9][0-9][0-9][|]')
        data = re.sub(p, '|\n', data)

        p = re.compile('[0-9][0-9][/][0-9][0-9][/][0-9][0-9][0-9][0-9][ ][0-9][0-9][:][0-9][0-9][:][0-9][0-9]')
        data = re.sub(p, '|\n', data)

        p = re.compile('[5][/][5][/][0-9][0-9][0-9][0-9][ ][0-9][0-9][:][0-9][0-9][:][0-9]')
        data = re.sub(p, '|\n', data)

        p = re.compile('[|: ][@]')
        data = re.sub(p, '|', data)

        p = re.compile('[|][0-9][0-9][:][0-9][0-9][:][0-9][:][0-9][0-9][:][0-9]')
        data = re.sub(p, '|', data)

        p = re.compile('[,][0-9][0-9][0-9][0-9][0-9][.[0-9][0-9][,]')
        data = re.sub(p, '|', data)


        p = re.compile('[,][0-9][0-9][0-9][.[0-9][0-9][,]')
        data = re.sub(p, '|', data)


        p = re.compile('[|][0-9][0-9][0-9][|]')
        data = re.sub(p, '|', data)


        p = re.compile('[|][0-9][0-9][|]')
        data = re.sub(p, '|', data)


        p = re.compile('[|][0-9][|]')
        data = re.sub(p, '|', data)


        data=data.replace('@01707','|01707')
        data=data.replace('@01442','|01442')
        data=data.replace('suffolk @','suffolk|')
        data=data.replace('@01903','|01903')
        data=data.replace(']]:|',']]')
        data=data.replace('|@','|')
        data=data.replace('adrian|davey2','adrian|davey')

        data = data.replace('|||', '|')
        data = data.replace('|||', '|')
        data = data.replace('|||', '|')
        data = data.replace('||', '|')

        data = data.replace('@@@', '@')
        data = data.replace('@@@', '@')
        data = data.replace('@@', '@')
        data = data.replace('@@', '@')




        data=data.replace('","','|')
        data = data.replace(',,', ',')
        data = data.replace(',,', ',')
        data = data.replace(',,', ',')




    with open(filepath + ".out.txt", 'w') as file:
            file.write(data)



process(sys.argv[1])





print(" Text replaced")