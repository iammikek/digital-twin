<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_supervar/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Supervar::\_\_construct

Construct a supervar route

# Description

public

Yaf_Route_Supervar::\_\_construct

string

supervar_name

Construct a supervar route. A supervar route expects a query variable to carry a PATH_INFO style URI.

# Parameters

`supervar_name`  
The name of the query variable that carries the URI.

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Route_Supervar::\_\_construct example

</div>

```
<?php
/**
 * Add a supervar route to the Yaf_Router route stack.
 *
 * The URI is expected in the query variable named below,
 * e.g. http://yourdomain.com/index.php?_url=/product/detail/id/10
 */
Yaf_Dispatcher::getInstance()->getRouter()->addRoute("supervar",
    new Yaf_Route_Supervar("_url")
);
?>

   
```

    /* http://yourdomain.com/index.php?_url=/product/detail/id/10
     * routes to the following values:
     */
    array(
      "controller" => "product",
      "module"     => "index", //(default)
      "action"     => "detail", //(default)
    )

    /**
     * and request parameters:
     */
    array(
      "id" => 10
    )

       

</div>

# See Also

Yaf_Route_Supervar::route

Yaf_Route_Supervar::assemble
