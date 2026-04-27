import strawberry

from api.graphql.user.resolvers import FileMutation, UserMutation, UserQuery


@strawberry.type
class Query(UserQuery):
    pass


@strawberry.type
class Mutation(UserMutation, FileMutation):
    pass
