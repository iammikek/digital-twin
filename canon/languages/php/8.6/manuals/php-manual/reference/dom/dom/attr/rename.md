<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/attr/rename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\Attr::rename

Changes the qualified name or namespace of an attribute

# Description

    void Dom\Attr::rename(string $namespaceURI, string $qualifiedName)

This method changes the qualified name or namespace of an attribute.

# Parameters

`namespaceURI`  
The new namespace URI of the attribute.

`qualifiedName`  
The new qualified name of the attribute.

# Return Values

# Errors/Exceptions

`DOMException` with code `Dom\NAMESPACE_ERR`  
Raised if there is an error with the namespace, as determined by `qualifiedName`.

`DOMException` with code `Dom\INVALID_MODIFICATION_ERR`  
Raised if there already exists an attribute in the element with the same qualified name.

# Examples

<div id="dom-attr.rename.example.basic" class="example">

<div class="title">

Dom\Attr::rename example to change both the namespace and qualified name

</div>

This changes the qualified name of `my-attr` to `my-new-attr` and also changes its namespace to `urn:my-ns`.

```
<?php

$doc = Dom\XMLDocument::createFromString('<root my-attr="value"/>');

$root = $doc->documentElement;
$attribute = $root->attributes['my-attr'];
$attribute->rename('urn:my-ns', 'my-new-attr');

echo $doc->saveXml();

?>

   
```

    <?xml version="1.0" encoding="UTF-8"?>
    <root xmlns:ns1="urn:my-ns" ns1:my-new-attr="value"/>

       

</div>

<div id="dom-attr.rename.example.only-name" class="example">

<div class="title">

Dom\Attr::rename example to change only the qualified name

</div>

This only changes the qualified name of `my-attr` and keeps the namespace URI the same.

```
<?php

$doc = Dom\XMLDocument::createFromString('<root my-attr="value"/>');

$root = $doc->documentElement;
$attribute = $root->attributes['my-attr'];
$attribute->rename($attribute->namespaceURI, 'my-new-attr');

echo $doc->saveXml();

?>

   
```

    <?xml version="1.0" encoding="UTF-8"?>
    <root my-new-attr="value"/>

       

</div>

# Notes

> [!NOTE]
> It is sometimes necessary to change the qualified name and namespace URI together in one step to not break any namespace rules.

# See Also

Dom\Element::rename
