from itertools import islice


class DemoCatalog:
    """Original demo offers built from the local freelancer sample services."""

    FIRST_ID = 1_000_000_000
    COUNT = 1_000
    SECTORS = (
        "online retail", "customer support", "logistics", "education",
        "hospitality", "marketing", "inventory", "field operations",
        "software teams", "local businesses", "nonprofits", "market research",
    )
    SCOPES = (
        ("pilot", "Test the approach on a small sample.", 0, 0),
        ("team rollout", "Prepare repeatable checks and a handoff for your team.", 30, 2),
        ("launch review", "Review edge cases and document recommendations before launch.", 60, 3),
        ("monthly audit", "Document recurring issues and recommend a review schedule.", 20, 1),
    )
    OFFERS = {
        "Natural Language Processing": (
            "Classify support tickets", "Tag product feedback", "Group customer emails",
            "Sort survey comments", "Flag urgent requests", "Route incoming inquiries",
            "Identify topics in reviews",
        ),
        "Computer Vision": (
            "Audit image labels", "Review image dataset coverage", "Find duplicate images",
            "Check annotation consistency", "Review visual quality", "Check object label coverage",
            "Review training image balance",
        ),
        "Data Analytics": (
            "Analyze spreadsheet trends", "Summarize sales data", "Clean survey results",
            "Compare weekly metrics", "Review inventory reports", "Summarize customer data",
            "Analyze campaign results",
        ),
    }

    def __init__(self, seed_gigs):
        seeds = tuple(seed_gigs)
        combinations = (
            (gig, offer, offer_index, sector, scope)
            for scope in self.SCOPES
            for sector in self.SECTORS
            for gig in seeds
            for offer_index, offer in enumerate(self.OFFERS[gig["category"]])
        )
        self.listings = tuple(
            self._listing(index, gig, offer, offer_index, sector, scope)
            for index, (gig, offer, offer_index, sector, scope) in enumerate(islice(combinations, self.COUNT))
        )

    def _listing(self, index, gig, offer, offer_index, sector, scope):
        name, description, surcharge, extra_days = scope
        return dict(
            gig, id=self.FIRST_ID + index, demo_number=index + 1,
            title=f"{offer} for {sector} · {name}",
            description=f"{offer} for {sector} workflows. {description}",
            packages=[dict(package, price=package["price"] + surcharge + 5 * offer_index,
                           delivery_days=package["delivery_days"] + extra_days,
                           description=f"{package['description']} {description}")
                      for package in gig["packages"]],
        )

    def get(self, gig_id):
        index = gig_id - self.FIRST_ID
        return self.listings[index] if 0 <= index < len(self.listings) else None
