let tags = gh_tags("oxc-project/oxc");
tags.reverse();

for tag in tags {
  if tag.starts_with("oxlint_") {
    tag.crop(8);
    rpm.version(tag);
    break;
  }
}
