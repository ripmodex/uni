# oct_str_to_inter (char* str, unsigned int* greska)
# gemininek vannak hozza fuzni valo, majd holnap min

.section .text
.global oct_str_to_inter
oct_str_to_inter:
	pushl %ebp
	movl %esp, %ebp
	pushl %edi
	pushl %ebx
	pushl %edx
	pushl %esi
	
	movl 8(%ebp), %ecx		# string adress
	movl 12(%ebp), %edx		# greska pointer
	
	cmpb $0, (%ecx)			# kimaradt, az ures string ellenorzes, fontos bite-ot kell nezni itt is
	je znakgreska
	
	movl $8, %ebx			# baza
	movl $0, %eax			# akkumulator -> rezultat
	

petlja:
	cmpb $0, (%ecx)			# kimaradt a string vege kezelese
	je krajstring
	
	cmpb $'0', (%ecx)		# kisebb-e mint az also hatar
	jb znakgreska
	
	cmpb $'7', (%ecx)		# nagyobb-e mint a felso hatar
	ja znakgreska
	
	mull %ebx			# a szorzasnal kell nezni carryt
	jc prekorecenje
	
	xorl %edx, %edx			# kikell nullazni, hogy tiszta legyen
	movb (%ecx), %dl
	subb $'0', %dl
	
	addl %edx, %eax			# osszeadasnal kell nezni carryt
	jc prekorecenje
	
	incl %ecx			# kimaradt a lenyeg a string pointer novelese
	
	jmp petlja
				
krajstring:	# kell ez is hogy nincs greska es ugyanugy elerni az pointeres megoldassal
	movl 12(%ebp), %ebx
	movl $0, (%ebx)
	jmp end
	
znakgreska:
	# movl $1, %eax
	#movl (%eax), %ecx
	#movl %ecx, 12(%ebp)
	
	movl 12(%ebp), %ebx		# lemented az adressot
	movl $1, (%ebx)			# az adressra teszed az greskat
	jmp end

prekorecenje:
	# movl $2, %eax
	# movl (%eax), %ecx
	# movl %ecx, 12(%ebp)
	
	movl 12(%ebp), %ebx		# lemented az adressot
	movl $2, (%ebx)			# az adressra teszed a greskat
	jmp end	

end:
	popl %esi
	popl %edx
	popl %ebx
	popl %edi
	movl %ebp, %esp
	popl %ebp
	ret

