Feature: Reports POS

  Background:
    Given estoy logueado en el POS

  Scenario: Informes, personal
    When accedo al módulo de informes
    And accedo al informe de personal
    Then compruebo el informe de personal