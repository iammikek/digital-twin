<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_static/assemble.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Static::assemble

Assemble a url

# Description

    string Yaf_Route_Static::assemble(array $info, [array $query])

Assemble a url.

# Parameters

`info`  

`query`  

# Return Values

Returns a `string`.

# Errors/Exceptions

Throws `Yaf_Exception_TypeError` if `info` keys `':c'` and `':a'` are not set.

# Examples

<div class="example">

<div class="title">

`Yaf_Route_Static::assemble`example

</div>

```
<?php

$router = new Yaf_Router();

$route  = new Yaf_Route_Static();

$router->addRoute("static", $route);

var_dump($router->getRoute('static')->assemble(
            array(
                ':a' => 'yafaction',
                'tkey' => 'tval',
                ':c' => 'yafcontroller',
                ':m' => 'yafmodule'
            ),
        )
);

var_dump($router->getRoute('static')->assemble(
            array(
                ':a' => 'yafaction',
                'tkey' => 'tval',
                ':c' => 'yafcontroller',
                ':m' => 'yafmodule'
            ),
            array(
                'tkey1' => 'tval1',
                'tkey2' => 'tval2'
            )
        )
);


   
```

    string(%d) "/yafmodule/yafcontroller/yafaction"
    string(%d) "/yafmodule/yafcontroller/yafaction?tkey1=tval1&tkey2=tval2"

       

</div>
