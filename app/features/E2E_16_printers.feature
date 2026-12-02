Feature: Printers POS
    
      Background:
        Given estoy logueado en el POS
    
      Scenario: Crear, modificar y eliminar una impresora
        When accedo a las impresoras
        Then creo una impresora
    #    #And modifico una impresora
    #    #And la impresora es modificada
        And busco la impresora
    #    #And voy a personalizar un ticket
    #    #And añado un creado
    #    #And modifico ese rol
    #    #And el rol es modificado
    #    #And borro ese rol
    #    #And el rol no es mostrado