# oct_str_to_inter (char* str, unsigned int* greska)

.section .text
.global oct_str_to_inter
oct_str_to_inter:
	pushl %ebp
	movl %esp, %ebp
	subl $4, %esp		# lokalna promenljive -> positive(+/none) or negative(-)
	pushl %edi
	pushl %ebx
	pushl %edx
	pushl %esi
	
	movl 8(%ebp), %ecx	# string adress
	movl 12(%ebp), %edx	# greska adress
	movl $0, -4(%esp)	# pos = 0/neg = 1
	
	movl $8, %ebx		# baza
	movl $0, %esi		# counter
	movl $0, %eax		# rezultat/akkumulator
	
	cmpb $0, (%ecx)		# ako je prazan string, FIGYELJ ODA HOGY AMIKOR BETU VAN AKKOR BYTE !!!!
	je znakgreska

	cmpb $'+', (%ecx)	# itt is Byte !!!
	je positive
	
	cmpb $'-', (%ecx)	# itt is Byte !!!
	je negative
	
petlja:
# tesomsz figyelj mar oda amikor betut nezzel akkor byte kell cmpb, ne szopas mar
	cmpb $0, (%ecx)		# itt is Byte !!!
	je krajstring

	cmpb $'0', (%ecx)	# itt is Byte !!!
	jb znakgreska

	cmpb $'7', (%ecx)	# itt is Byte !!!
	ja znakgreska
	
	mull %ebx
	jc prekorecenje

	xorl %edx, %edx		# edx treba biti nula pre multiple
	movb (%ecx), %dl
	subb $'0', %dl
	
	addl %edx, %eax
	jc prekorecenje
	
	incl %esi
	incl %ecx
	
	jmp petlja
	
positive:
	movl $0, -4(%esp)
	incl %ecx
	incl %esi
	jmp petlja
	
negative:
	movl $1, -4(%esp)
	incl %ecx
	incl %esi
	jmp petlja

znakgreska:
	movl 12(%ebp), %ebx
	movl $1, (%ebx)
	jmp end	
	
prekorecenje:
	movl 12(%ebp), %ebx
	movl $2, (%ebx)
	jmp end		
	
krajstring:
	# kell meg a negalas akkor ha negativ a szam
	
	cmpl $1, -4(%esp)
	je negativecheck
	
	#pozitiv elojel de negativ szam lesz akkor overflow van es atugrott a hataron
	
	testl %eax, %eax	#elojel check fontos jegyezd meg !!!
	js prekorecenje
	jmp okend
	
negativecheck:
	# ha tul nagy a szam akkor oveflow lesz es ez a hatarja a 32bitnek ezert kell
	cmpl $0x80000000, %eax
	ja prekorecenje
	
	# negalas utan kell nezni hogy van-e overflow, mert csak ott lehet egy oznacen broj
	negl %eax		
	#jo prekorecenje		# igy mar cmpl szuri ez nem kell

okend:
# muszaj hogy a vegen legyen hiszen atugorna a checket meg a negalast is ha az elejen lenne mint elobb
	movl 12(%ebp), %ebx
	movl $0, (%ebx)
	jmp end	
	
end:
	popl %edi
	popl %edx
	popl %ebx
	popl %edi
	movl %ebp, %esp
	popl %ebp
	ret
	

