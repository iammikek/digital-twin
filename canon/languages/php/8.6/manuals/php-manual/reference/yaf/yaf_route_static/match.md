<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_static/match.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Static::match

Whether the route matches a URI

# Description

    bool Yaf_Route_Static::match(string $uri)

Determine whether the static route matches a URI. Since the static route matches any URI, this method always returns `true`.

# Parameters

`uri`  
The URI to check.

# Return Values

Always returns `true`.

# Examples

<div class="example">

<div class="title">

Yaf_Route_Static::match example

</div>

```
<?php
$route = new Yaf_Route_Static();

/* the static route matches any URI */
var_dump($route->match("/product/detail/id/10"));
var_dump($route->match("/"));
?>

   
```

    bool(true)
    bool(true)

       

</div>

# See Also

Yaf_Route_Static::route
