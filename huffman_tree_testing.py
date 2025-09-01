

frequencies=[[0.01,"z"],[0.02,"q"],[0.05,"m"],[0.07,"h"],[0.1,"i"],[0.15,"p"],[0.2,"a"],[0.25,"t"],[0.3,"e"]]
#(freq based text encoding, works by encoding fewer than standard bits to more frequent letters, while more frequent ones are less relevant)
#(tree is needed because otherwise binary stream indistinguishable and ambiguity so on et cetera and so forth AAA FIRST DAY OF A LEVELS TOMORROW SINRSJNGJHSERGLKJDRNSGKJE)
#idk i dimly remember watching a dodgy tom scott video in year 9 or smthn

def sort_key(item):
    return item[0]

def freq_to_tree(huff_map):
    while len(huff_map)>1:
        print(huff_map)
        combined_item=[sum([huff_map[0][0],huff_map[1][0]]),[huff_map[0][1],huff_map[1][1]]]
        huff_map.pop(0)
        huff_map.pop(0)
        print(combined_item)
        huff_map.append(combined_item)
        huff_map.sort(key=sort_key)#just gets rid of unnecessary brackets
    return huff_map[0][1]  #"Erm ackshually thish shows errors on some smaller length maps" shut your gob this very instant (it's 21:27 and it's september tomorrow so i cant be arsed)
print(freq_to_tree(frequencies))

example_tree_for_nice_bracket_colouring=[['t', ['i', 'p']], ['e', [['h', [['z', 'q'], 'm']], 'a']]]
# more frequent letters get a 2 bit code (t->00,)

def bin_to_code(bin_code,huff_map):
    bin_code=str(bin_code)
    bit=int(bin_code[1])
    if type(huff_map[bit])!=list:
        return huff_map[bit]
    else:
        return bin_to_code(f"b{str(bin_code)[2:]}",huff_map[bit]) #the "b" at the start is to stop python from classing "00" as just False, instead of as a string/int hybrid fellow

print(bin_to_code("b010",freq_to_tree(frequencies))) #IT WORKS!!!!!!!!!!!!!!!!!!!!!!!