from stats import get_num_words
from stats import get_num_character  
import sys 

if(len(sys.argv) != 2):
   print("Usage: python3 main.py <path_to_book>");
   sys.exit(1); 

path1 = sys.argv[1];

def get_book_text(pathFile):
 return f"{pathFile}"
  
def main(file):
  with open(file) as r :
      content =  r.read();
  return get_num_words(content) , get_num_character(content) ;

print(
f'============ BOOKBOT ============\n'
f'Analyzing book found at books/frankenstein.txt...\n'
f'----------- Word Count ----------\n' 
f'Found {main(get_book_text(path1))[0]} total words\n'
f'--------- Character Count -------\n')
for key , value in sorted(main(get_book_text(path1))[1].items(), key = lambda x : x[1] , reverse = True):
     print(f'{key}: {value}\n');

