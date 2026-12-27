from base import *
edit(438,('There are many',r'\topic{CHAPTER 1}'+'\n\nThere are many'))
edit(439,('Polynominals','Polynomials'))
for i in list(pages):
 if i>441:del pages[i]
save()
