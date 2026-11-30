<!-- Source: PHP Documentation, php/doc-en, language/wrappers/expect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="stream_wrapper">

expect://

</div>

<div data-wrapper="1" role="stream_wrapper">

Process Interaction Streams

</div>

# Description

<div data-wrapper="1" role="stream_wrapper">

Streams opened via the `expect://` wrapper provide access to process's stdin, stdout and stderr via PTY.

</div>

> [!NOTE]
> In order to use the `expect://` wrapper, the [Expect](https://pecl.php.net/package/expect) extension available from [PECL](https://pecl.php.net/) must be installed.

<div data-wrapper="1" role="stream_wrapper">

`expect://` (PECL)

</div>

# Usage

<div data-wrapper="1" role="stream_wrapper">

- `expect://command`

</div>

# Options

| Attribute                                             | Supported |
|-------------------------------------------------------|-----------|
| Restricted by [allow_url_fopen](#ini.allow-url-fopen) | No        |
| Allows Reading                                        | Yes       |
| Allows Writing                                        | Yes       |
| Allows Appending                                      | Yes       |
| Allows Simultaneous Reading and Writing               | No        |
| Supports `stat`                                       | No        |
| Supports `unlink`                                     | No        |
| Supports `rename`                                     | No        |
| Supports `mkdir`                                      | No        |
| Supports `rmdir`                                      | No        |

Wrapper Summary {role="stream_wrapper"}
