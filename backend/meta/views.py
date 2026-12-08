from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import MetaEconomia
from .serializers import MetaEconomiaSerializer

@api_view(['GET', 'POST'])
def metas_lista(request):
    if request.method == 'GET':
        s = MetaEconomiaSerializer(
            MetaEconomia.objects.all(), many=True)
        return Response(s.data)

    s = MetaEconomiaSerializer(data=request.data)
    if s.is_valid():
        s.save()
        return Response(s.data, status=201)
    return Response(s.errors, status=400)