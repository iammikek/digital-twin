<!-- Source: PHP Documentation, php/doc-en, reference/iconv/constants.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Predefined Constants

It is possible to identify at runtime which `iconv` implementation is adopted by this extension.

| Name                       | Type     | Description                |
|----------------------------|----------|----------------------------|
| `ICONV_IMPL` (`string`)    | `string` | The implementation name    |
| `ICONV_VERSION` (`string`) | `string` | The implementation version |

`iconv` implementation constants

> [!NOTE]
> Writing implementation-dependent scripts with these constants is strongly discouraged.

The following constants are also available:

| Name | Type | Description |
|----|----|----|
| `ICONV_MIME_DECODE_STRICT` (`int`) | `int` | A bitmask used for `iconv_mime_decode` |
| `ICONV_MIME_DECODE_CONTINUE_ON_ERROR` (`int`) | `int` | A bitmask used for `iconv_mime_decode` |

Other `iconv` constants
