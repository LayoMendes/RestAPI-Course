ANOTAÇÕES PARA TESTE

## O que é REST?

Representational State Transfer. (Transferecia de estado reresentacional.)

## Os 6 principios do REST

----

## 1. Cliente-Servidor

Cliente e servidor são INDEPENDENTES.


EX: Pizzaria

- Cliente faz o pedido.
- Cozinha prepara.
- Eles não precisam saber como o outro funciona.

No mundo dev:

- Front-end faz uma requisição.
- Back-end responde.


----

## 2. Stateless (Sem estado)

O servidor **não guarda informações de requisições anteriores**

Cada requisição recebida deve conter **todas as informações necessárias**

Ex: Também pizzaria

- Cada pedido deve conter todos os detalhes 
- Não se importa com o que foi pedido anteriormente

----

## 3. Cache

As respostas **PODEM** ser armazenadas para que a reutilização.

Ex:

- Você pergunta ao seu vizinho sobre o trânsito.
- Ele confere, responde.
- Se eu perguntar novamene depois, ele pode reutilizar a resposta.

## 4. Interface Uniforme (Coração do REST)

- Devem seguir um contrato padronizado.

- Métodos HTTP tem um significado claro 

- Respostas são padronizadas. (ex: 404 (not found), 200 (ok), 500 (Erro interno de servidor))


- Get -> Buscar
- Post -> Criar
- Put -> Atualizar
- Delete -> Apagar

/buscarPedidos seria errado pois fica redundante, pois o get já informa que será uma busca. 

/pedidos ok, pois o verbo já eestá imbutido no método HTTP.

---


## 5. Sistemas em camadas

O cliente **Não sabe o que acontece entre ele e o servidor**

Pode haver:
- Load Balancer
- Firewall
- Cache

O que importa é que a resposta chegue. 

----

## 6. Código sob demanda

O servidor PODE enviar código para o cliente executar.
Ex: HTML, css, js.





