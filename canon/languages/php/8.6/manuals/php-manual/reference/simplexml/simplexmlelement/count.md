<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::count

Counts the children of an element

# Description

    int SimpleXMLElement::count()

This method counts the number of children of an element.

# Parameters

# Return Values

Returns the number of elements of an element.

# Examples

<div class="example">

<div class="title">

Counting the number of children

</div>

```
<?php
$xml = <<<EOF
<people>
 <person name="Person 1">
  <child/>
  <child/>
  <child/>
 </person>
 <person name="Person 2">
  <child/>
  <child/>
  <child/>
  <child/>
  <child/>
 </person>
</people>
EOF;

$elem = new SimpleXMLElement($xml);

foreach ($elem as $person) {
    printf("%s has got %d children.\n", $person['name'], $person->count());
}
?>

    
```

    Person 1 has got 3 children.
    Person 2 has got 5 children.

        

</div>

# See Also

SimpleXMLElement::children
