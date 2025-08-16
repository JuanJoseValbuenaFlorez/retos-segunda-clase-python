print("indique sus notas")
nota1= int(input(">"))
nota2= int(input(">"))
nota3= int(input(">"))

promedio = (nota1 + nota2 + nota3)

promedio_final = (promedio//3)

print(promedio_final)

if(promedio_final>=36):
    print("pasaste felicidades te mereces un premio tal vez un viaje a europa o una consola o algo por el estilo muy biennnn siii")
elif(promedio_final>=35):
    print("uyyyyyy pasaste raspando. tu no merces ni un regaño ni un premio asi que ahora ¡PONTE A ESTUDIAR TONTO! A VER si sacas mejores notas en esta materia")
else:
    print("muy mal perdiste esta materia debes estudiar mas ¿sabes que te mereces?:un buen regaño y un buen castigo eres un verdadero  BOBO TONTO NO SIRVES PARA NADA ¡ PONTE A ESTUDIAR MASSSS! USSHHHH")