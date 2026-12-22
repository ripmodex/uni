# autor: Imenko Prezimić INDEX sv1234-2023
.section .data
	unos_poruka: .ascii "Unesite niz: "
	unos_poruka_len = . - unos_poruka
	MAX_LEN = 50
	unos_str: .fill MAX_LEN, 1, 42
	
	neg_flag: .byte 0	# da li je trenutni broj poz ili neg
	poz_suma: .long 0
	poz_cnt: .long 0
	poz_as: .long 0
	neg_suma: .long 0
	neg_cnt: .long 0
	neg_as: .long 0
	
	rezultat_poruka: .ascii "Rezultat greske je: "
	rezultat_poruka_len = . - rezultat_poruka
	kod_greske: .ascii "0\n"
	kod_greske_len = . - kod_greske
	
	isti: .ascii "Iste su aritmeticke sredine pozitivnih i negativnih brojeva!\n"
	isti_len = . - isti
	pozitivni: .ascii "Veca je aritmeticka sredina pozitivnih brojeva!\n"
	pozitivni_len = . - pozitivni
	negativni: .ascii "Veca je aritmeticka sredina negativnih brojeva!\n"
	negativni_len = . - negativni
	
	prekoracenje_poruka: .ascii "Prekoracenje!\n"
	prekoracenje_len = . - prekoracenje_poruka
	
	operand: .ascii "Neodgovarajuci operand!\n"
	operand_len = . - operand
	
.section .text
.global main

.macro ispis str_add, str_len
	movl $4, %eax
	movl $1, %ebx
	movl \str_add, %ecx
	movl \str_len, %edx
	int $0x80
.endm

main:
	ispis $unos_poruka, $unos_poruka_len
	movl $3, %eax
	movl $0, %ebx
	movl $unos_str, %ecx
	movl $MAX_LEN, %edx
	int $0x80
	
	movl $unos_str, %esi
	
konverzija_priprema:	
	movl $0, %eax
	movl $10, %ecx
	movl $0, %ebx	# pomocni
	movb $0, neg_flag
	
	cmpb $'+', (%esi)
	je preskoci
	cmpb $'-', (%esi)
	jne konverzija
	movb $1, neg_flag
	
preskoci:
	incl %esi
	
konverzija:
	cmpb $10, (%esi)
	je kraj_konv
	cmpb $' ', (%esi)
	je kraj_konv
	cmpb $'0', (%esi)
	jb greska
	cmpb $'9', (%esi)
	ja greska
	movb (%esi), %bl
	mull %ecx
	jc prekoracenje
	subb $'0', %bl
	addl %ebx, %eax
	incl %esi
	jmp konverzija
	
greska:
	ispis $operand, $operand_len
	movl $kod_greske, %edi
	movb $'2', (%edi)
	jmp kraj

prekoracenje:
	ispis $prekoracenje_poruka, $prekoracenje_len
	movl $kod_greske, %edi
	movb $'1', (%edi)
	jmp kraj
		
kraj_konv:
	cmpb $0, neg_flag
	je poz
	# neg
	addl %eax, neg_suma
	incl neg_cnt
	jmp sledeci_broj
	
poz:
	addl %eax, poz_suma
	incl poz_cnt
	jmp sledeci_broj
	
sledeci_broj:
	cmpb $10, (%esi)
	je aritmeticka_sredina
	incl %esi
	jmp konverzija_priprema
	
aritmeticka_sredina:	
	movl $kod_greske, %edi
	movb $'0', (%edi)
	
	movl poz_suma, %eax
	movl $0, %edx
	divl poz_cnt
	movl %eax, poz_as
	
	movl neg_suma, %eax
	movl $0, %edx
	divl neg_cnt
	
	cmpl %eax, poz_as
	ja poz_veci
	jb neg_veci
	je jednaki
	
poz_veci:
	ispis $pozitivni, $pozitivni_len
	jmp kraj
	
neg_veci:
	ispis $negativni, $negativni_len
	jmp kraj
	
jednaki:
	ispis $isti, $isti_len
	jmp kraj	
kraj:	
	ispis $rezultat_poruka, $rezultat_poruka_len
	ispis $kod_greske, $kod_greske_len
	movl $1, %eax
	movl $0, %ebx
	int $0x80
	
	
