<!-- Source: PHP Documentation, php/doc-en, reference/intl/resourcebundle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Localized software products often require sets of data that are to be customized depending on current locale, e.g.: messages, labels, formatting patterns. ICU resource mechanism allows to define sets of resources that the application can load on locale basis, while accessing them in unified locale-independent fashion.

</div>

<div data-wrapper="1" role="class">

This class implements access to ICU resource data files. These files are binary data arrays which ICU uses to store the localized data.

</div>

<div data-wrapper="1" role="class">

ICU resource bundle can hold simple resources and complex resources. Complex resources are containers which can be either integer-indexed or string-indexed (just like PHP arrays). Simple resources can be of the following types: string, integer, binary data field or integer array.

</div>

<div data-wrapper="1" role="class">

`ResourceBundle` supports direct access to the data through array access pattern and iteration via [foreach](#control-structures.foreach), as well as access via class methods. The result will be PHP value for simple resources and `ResourceBundle` object for complex ones. All resources are read-only.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

ResourceBundle

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

IteratorAggregate

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

## Changelog

| Version | Description |
|----|----|
| 8.0.0 | `ResourceBundle` implements IteratorAggregate now. Previously, Traversable was implemented instead. |
| 7.4.0 | `ResourceBundle` implements Countable now. |

# See Also

<div data-wrapper="1" role="class">

[ ICU Resource Management ](https://unicode-org.github.io/icu/userguide/locale/resources.html), [ICU Data](https://unicode-org.github.io/icu/userguide/icu_data/)

</div>
