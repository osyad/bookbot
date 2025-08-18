def get_num_words(text):
   return len(text.split());

def get_num_character(text):
    unique_list = list(set(list(text.lower())))
    unique_list.remove(" ")
    final_dict = {};
    for x in range(len(unique_list)):
       if(x!= " ") : 
         final_dict[unique_list[x]] = list(text.lower()).count(unique_list[x]) ;
    return final_dict ;  
