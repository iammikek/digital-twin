<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_supervar/assemble.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Supervar::assemble

Assemble a url

# Description

    string Yaf_Route_Supervar::assemble(array $info, [array $query])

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

`Yaf_Route_Supervar::assemble` example

</div>

```
<?php

$router = new Yaf_Router();

$route  = new Yaf_Route_Supervar('r');

$router->addRoute("supervar", $route);

var_dump($router->getRoute('supervar')->assemble(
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
));

try {
var_dump($router->getRoute('supervar')->assemble(
        array(
              ':a' => 'yafaction',
              'tkey' => 'tval',
              ':m' => 'yafmodule'
        ),
        array(
              'tkey1' => 'tval1',
              'tkey2' => 'tval2',
              1 => array(),
        )
));
} catch (Exception $e) {
    var_dump($e->getMessage());
}

   
```

    string(%d) "?r=/yafmodule/yafcontroller/yafaction&tkey1=tval1&tkey2=tval2"
    string(%d) "You need to specify the controller by ':c'"

       

</div>
