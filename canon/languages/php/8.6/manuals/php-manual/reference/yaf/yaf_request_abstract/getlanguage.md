<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getlanguage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getLanguage

Retrieve the client's preferred language

# Description

    string Yaf_Request_Abstract::getLanguage()

Retrieve the client's preferred language

# Parameters

# Return Values

The preferred language string, or `null` if it cannot be determined.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getLanguage example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        // Assuming the client sends "Accept-Language: zh-CN"
        $language = $this->getRequest()->getLanguage();

        var_dump($language);
    }
}
?>
   
```

    string(5) "zh-CN"

       

</div>

# See Also

Yaf_Request_Abstract::getServer

Yaf_Request_Abstract::getEnv
