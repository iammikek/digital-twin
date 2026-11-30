<!-- Source: PHP Documentation, php/doc-en, reference/xml/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

This extension uses an expat compat layer by default. It can use also expat, which can be found at <https://libexpat.github.io/>. The Makefile that comes with expat does not build a library by default, you can use this make rule for that:

```
libexpat.a: $(OBJS)
    ar -rc $@ $(OBJS)
    ranlib $@

   
```

A source RPM package of expat can be found at <https://sourceforge.net/projects/expat/>.

## Resource Types

Prior to PHP 8.0.0, the `xml` resource as returned by `xml_parser_create` and `xml_parser_create_ns` referenced an xml parser instance to be used with the functions provided by this extension.
