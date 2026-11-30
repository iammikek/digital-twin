<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_regex/assemble.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Regex::assemble

Assemble a url

# Description

    string Yaf_Route_Regex::assemble(array $info, [array $query])

Assemble a url.

# Parameters

`info`  

`query`  

# Return Values

Returns `string` on success or `null` on failure.

# Examples

<div class="example">

<div class="title">

`Yaf_Route_Regex::assemble`example

</div>

```
<?php

$router = new Yaf_Router();

$route  = new Yaf_Route_Regex(
            "#^/product/([^/]+)/([^/])+#",
            array(
                'controller' => "product",  //route to product controller,
                ),
            array(),
            array(),
            '/:m/:c/:a'
        );

$router->addRoute("regex", $route);

var_dump($router->getRoute('regex')->assemble(
            array(
                ':m' => 'module',
                ':c' => 'controller',
                ':a' => 'action'
                ),
            array(
                'tkey1' => 'tval1',
                'tkey2' =>
                'tval2'
                )
            )
        );

   
```

    string(49) "/module/controller/action?tkey1=tval1&tkey2=tval2"

       

</div>
