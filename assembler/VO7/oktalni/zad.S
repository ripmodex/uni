# inter_to_oct_str (unsigned int broj, char* str, unsigned int duzina);
# meg gyakorold eztet, jobban Boti!!

.section .text
.global inter_to_oct_str
inter_to_oct_str:
	pushl %ebp
	movl %esp, %ebp
	pushl %edi
	pushl %ebx
	pushl %edx
	pushl %esi
	
	movl 8(%ebp), %eax		# broj - koji zelimo da menjamo do oktalni
	movl 12(%ebp), %ecx		# str - adresa gde cuvamo interni oblik
	movl 16(%ebp), %esi		# duzina - koliko max cifra mozemo imamo
	movl $0, %edi
	
	movl $8, %ebx			# baza
	
	cmpl $2, %ecx			# ha duzina kisebb mint 2
	jb greska
	
petlja:
	xorl %edx, %edx			# ki nullazzuk osztas elott
	divl %ebx
	addb $'0', %dl			# 0 ascii erteket adjuk hozza a maradekhoz ami %edx-ben van
	movb %dl, (%ecx, %edi, 1)
	incl %edi
	andl %eax, %eax			# ha %eax nulla akkor fejezzuk mert nem lehet osztani tovabb
	jz krajstring
	jmp petlja

greska:
	movl $1, %eax
	jmp end

krajstring:
	cmpl %esi, %edi
	jae greska
	
	movb $0, (%ecx, %edi, 1)
	decl %edi			# kraj stringa bez \0
	movl $0, %esi			# pocetka stringa
	
	movl $0, %eax			# nemamo error, onda treba biti izlazni kod 0
	movl $0, %edx			# seged valtozo a forditashoz
	
obrni:
# meg lett a hiba, az volt hogy ez igen jol irtad a feltelt, csak a valtzokat cserelted fel
# cmpl elso = kraj stringa, masodik = pocetak stringa
#	jae end
# ezt kell megjegyezned vagy meg csak atgondolni mi hol van pontosabban
	cmpl %edi, %esi
	jae end
	
	movb (%ecx, %esi, 1), %dl	# prvi char
	movb (%ecx, %edi, 1), %dh 	# zadnji char
	
	movb %dl, (%ecx, %edi, 1)	# prvi menjamo sa zadnji
	movb %dh, (%ecx, %esi, 1)	# zadnji menjamo sa prvi
	
	incl %esi			# prvi -> drugi
	decl %edi			# zadnji -> prezadnji
	jmp obrni
	
end:
	movl %ecx, 8(%ebp)		# sacuvamo adressa stringa sta smo dobili
	popl %esi
	popl %edx
	popl %ebx
	popl %edi
	movl %ebp, %esp
	popl %ebp
	ret

