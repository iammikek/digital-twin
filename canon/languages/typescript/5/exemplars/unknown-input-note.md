# Exemplar: review note on untyped input

`JSON.parse` returns `any` here, and the value flows straight into `order.total`. Type it as `unknown`, then validate it into an `Order` type (a small guard or schema) before use. Once validated, the rest of the function can stay strict without casts.
