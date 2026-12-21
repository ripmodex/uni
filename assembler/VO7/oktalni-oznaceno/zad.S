# inter_to_oct_str (int broj, char* str, unsigned int duzina)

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
	
	# cmpl $2, %edx		# ez nem eleg kell kulon nezni +/- esetben is
	
	testl %eax, %eax	# ezzel nezzuk meg hogy negativ-e
	jns positive
	
	cmpl $3, %edx
	jb duzinagreska
	
	movb $'-', (%edi)
	incl %edi
	incl %esi		# novelni kell a countert, mert mar egy lepes mar megvolt, hiszen az elso lepes az hogy - van ott
	
	negl %eax		# pozitivval kell tenni a negativ szamot, lehessen dolgozni
	jmp petlja
	
positive:
	cmpl $2, %edx
	jb duzinagreska

petlja:
	movl 16(%ebp), %edx
	decl %edx		# a string vegen levo \0 miatt kell, es 0 is mukodjon
	cmpl %esi, %edx
	jbe duzinagreska	# below kell
	
	xorl %edx, %edx
	divl %ebx
	
	addb $'0', %dl
	movb %dl, (%edi)
	incl %edi
	incl %esi
	
	andl %eax, %eax
	jz krajstring
	
	jmp petlja

krajstring:
	movb $0, (%edi)		# kimarad a stringnek a vege adasa, ez fontos !!!!
	
	decl %esi		# last char
	movl $0, %edi		# first char
	movl 12(%ebp), %ebx	# string adress
	movl (%ebx, %edi, 1), %eax	# first
	
	cmpb $'-', %al		# is it negative? -> bite kell -> cmpb
	jne rotate

	incl %edi		# if negative, then start from the 2nd index, 1st is -
	
rotate:
	cmpl %edi, %esi
	jbe krajrotate
	
	movb (%ebx, %edi, 1), %al	# first
	movb (%ebx, %esi, 1), %cl	# last
	
	movb %al, (%ebx, %esi, 1)	# new last
	movb %cl, (%ebx, %edi, 1)	# new first
	
	incl %edi	# increase first
	decl %esi	# decrease last

	jmp rotate
	
krajrotate:
	movl $0, %eax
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
	
