<!-- Source: PHP Documentation, php/doc-en, reference/xattr/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

To use xattr, you will need libattr installed. It is available at <https://savannah.nongnu.org/projects/attr/>.

> [!NOTE]
> These functions only work on filesystems that support extended attributes, and have them enabled at mount time. Some common filesystems that support extended attributes are `ext2`, `ext3`, `reiserfs`, `jfs`, and `xfs`.
