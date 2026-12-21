# inter_to_oct_str (unsigned int broj, char* str, unsigned int duzina)

.section .text
.global inter_to_oct_str
inter_to_oct_str:
	pushl %ebp
	movl %esp, %ebp
	pushl %edi
	pushl %ebx
	pushl %edx
	pushl %esi
	
	movl 8(%ebp), %eax	# broj
	movl 12(%ebp), %edi	# string adress
	movl 16(%ebp), %edx	# duzina
	
	movl $8, %ebx		# baza
	movl $0, %esi		# counter
	
	cmpl $2, %edx
	jb duzinagreska
	
petlja:
	movl 16(%ebp), %edx
	decl %edx		# kell egy hely a '\0'-nek
	cmpl %esi, %edx
	jbe duzinagreska
	
	xorl %edx, %edx
	divl %ebx
	
	addb $'0', %dl		# kimaradt a hozza adasa, vegul is szam legyen, $'0' is jo
	
	movb %dl, (%edi)
	incl %edi
	incl %esi		# szamlalot is kell novelni, kitudjunk lepni ha tul hosszu

	andl %eax, %eax		# ezt a vegen kell nezni, hogy a 0 is bele keruljon
	jz krajstring

	jmp petlja
		
krajstring:
	movb $0, (%edi)		# figyelj hogy mikor kell bite-ot tenni !!!
	movl %esi, %edi		# poslednji character
	decl %edi
	movl $0, %esi		# prvi character
	movl 12(%ebp), %ebx	# string adress
	jmp rotate
	
rotate:
	cmpl %esi, %edi
	jbe krajrotate
	
	movb (%ebx, %edi, 1), %cl	# poslednji char
	movb (%ebx, %esi, 1), %al	# prvi char
	
	movb %al, (%ebx, %edi, 1)	# novi zadnji
	movb %cl, (%ebx, %esi, 1)	# novi poslednji
	
	incl %esi	# kimaradt, novelni az elsot
	decl %edi	# kimaradt, csokenteni az utcsot
	jmp rotate
	
krajrotate:
	movl $0, %eax
	#movl (%ebx), %ecx -> feleslegesek ezek a sorok
	#movl %ecx, 8(%ebp)
	jmp end

	
duzinagreska:
	movl $1, %eax
	jmp end

end:	
	popl %esi
	popl %edx
	popl %ebx
	popl %edi
	movl %ebp, %esp
	popl %ebp
	ret
