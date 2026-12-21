let tags = gh_tags("oxc-project/oxc");
tags.reverse();

for tag in tags {
  if tag.starts_with("oxfmt_") {
    tag.crop(7);
    rpm.version(tag);
    break;
  }
}
